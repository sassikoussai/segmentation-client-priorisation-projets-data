"""
Pipeline RFM + K-means — Projet 6 (Segmentation client).
Données : placez `online_retail_II.xlsx` (UCI dataset 502) dans `data/`
         — voir `data/README_TELECHARGEMENT.md`. Repli : `Online_Retail.xlsx`.
Date de référence R : 2011-12-31 (cahier des charges).
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
OUT = ROOT / "outputs"
FIG = OUT / "figures"
OUT.mkdir(exist_ok=True)
FIG.mkdir(exist_ok=True)

REFERENCE_DATE = pd.Timestamp("2011-12-31")

REQUIRED_COLS = {
    "InvoiceNo",
    "StockCode",
    "Description",
    "Quantity",
    "InvoiceDate",
    "UnitPrice",
    "CustomerID",
    "Country",
}

# Fichier UCI « Online Retail II » : en-têtes différentes d’Online Retail I
RENAME_RETAIL_II = {
    "Invoice": "InvoiceNo",
    "Price": "UnitPrice",
    "Customer ID": "CustomerID",
}


def resolve_data_path() -> Path:
    """Priorité : Online Retail II (brief) puis repli Online Retail (UCI 00352)."""
    candidates = [
        DATA_DIR / "online_retail_II.xlsx",
        DATA_DIR / "Online_Retail_II.xlsx",
        ROOT / "datta" / "online_retail_II.xlsx",
        ROOT / "datta" / "Online_Retail_II.xlsx",
        DATA_DIR / "Online_Retail.xlsx",
    ]
    for p in candidates:
        if p.exists():
            return p
    raise FileNotFoundError(
        "Aucun fichier de données dans data\\. Téléchargez online_retail_II.xlsx depuis l'UCI "
        "(dataset 502) et placez-le dans data\\ — voir data\\README_TELECHARGEMENT.md"
    )


def _normalize_retail_columns(chunk: pd.DataFrame) -> pd.DataFrame:
    chunk = chunk.rename(columns={k: v for k, v in RENAME_RETAIL_II.items() if k in chunk.columns})
    return chunk


def load_transactions(path: Path) -> pd.DataFrame:
    xl = pd.ExcelFile(path)
    frames: list[pd.DataFrame] = []
    for sheet in xl.sheet_names:
        chunk = pd.read_excel(path, sheet_name=sheet, parse_dates=["InvoiceDate"])
        chunk = _normalize_retail_columns(chunk)
        if not REQUIRED_COLS.issubset(chunk.columns):
            continue
        chunk["InvoiceNo"] = chunk["InvoiceNo"].astype(str)
        chunk["StockCode"] = chunk["StockCode"].astype(str)
        chunk["Description"] = chunk["Description"].astype(str)
        chunk["CustomerID"] = pd.to_numeric(chunk["CustomerID"], errors="coerce")
        frames.append(chunk)
    if not frames:
        raise ValueError(
            f"Aucune feuille exploitable dans {path.name} (colonnes attendues : {sorted(REQUIRED_COLS)})"
        )
    return pd.concat(frames, ignore_index=True)


def clean(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df = df[~df["InvoiceNo"].str.startswith("C", na=False)]
    df = df[df["CustomerID"].notna()]
    df = df[(df["Quantity"] > 0) & (df["UnitPrice"] >= 0)]
    df["LineTotal"] = df["Quantity"] * df["UnitPrice"]
    return df


def export_phase2_eda(raw: pd.DataFrame, clean_df: pd.DataFrame) -> None:
    """Livrables exploration — Phase 2 CRISP-DM (figures + synthèse JSON)."""
    p2 = OUT / "phase2"
    p2.mkdir(exist_ok=True)

    miss_cust = float(raw["CustomerID"].isna().mean() * 100)
    n_cancel = int(raw["InvoiceNo"].str.startswith("C", na=False).sum())
    neg_price = int((raw["UnitPrice"] < 0).sum())
    neg_qty = int((raw["Quantity"] <= 0).sum())

    top_countries = (
        clean_df.groupby("Country", as_index=False)
        .agg(lignes=("InvoiceNo", "count"), ca=("LineTotal", "sum"), clients=("CustomerID", "nunique"))
        .sort_values("ca", ascending=False)
    )
    top_countries.head(20).to_csv(p2 / "top20_pays_ca.csv", index=False, encoding="utf-8-sig")

    rev_client = clean_df.groupby("CustomerID", as_index=False).agg(revenue=("LineTotal", "sum"))
    rev_client.describe(percentiles=[0.25, 0.5, 0.75, 0.9, 0.95, 0.99]).to_csv(
        p2 / "describe_revenu_client.csv", encoding="utf-8-sig"
    )

    tx_per = clean_df.groupby("CustomerID").size()
    tx_per.describe(percentiles=[0.5, 0.9, 0.95, 0.99]).to_csv(p2 / "describe_nb_lignes_par_client.csv", encoding="utf-8-sig")

    clean_df = clean_df.copy()
    clean_df["ym"] = clean_df["InvoiceDate"].dt.to_period("M")
    ca_mois = clean_df.groupby("ym", as_index=False).agg(ca=("LineTotal", "sum"), lignes=("InvoiceNo", "count"))
    ca_mois.to_csv(p2 / "ca_par_mois.csv", index=False, encoding="utf-8-sig")

    plt.figure(figsize=(10, 4))
    plt.plot(ca_mois["ym"].astype(str), ca_mois["ca"], marker=".", markersize=4)
    plt.xticks(rotation=45, ha="right")
    plt.ylabel("CA (£)")
    plt.title("Saisonnalité : chiffre d'affaires par mois")
    plt.tight_layout()
    plt.savefig(FIG / "phase2_ca_mensuel.png", dpi=150)
    plt.close()

    s = clean_df["LineTotal"]
    if len(s) > 400_000:
        s = s.sample(400_000, random_state=42)
    plt.figure(figsize=(8, 4))
    plt.hist(np.log1p(s.clip(lower=0)), bins=80, color="steelblue", edgecolor="none", alpha=0.85)
    plt.xlabel("log(1 + montant ligne)")
    plt.ylabel("Fréquence")
    plt.title("Distribution des montants de ligne (longue traîne)")
    plt.tight_layout()
    plt.savefig(FIG / "phase2_hist_montant_ligne_log.png", dpi=150)
    plt.close()

    plt.figure(figsize=(8, 4))
    tpc = tx_per.clip(upper=tx_per.quantile(0.99))
    plt.hist(tpc, bins=60, color="darkslategray", edgecolor="none", alpha=0.85)
    plt.xlabel("Nombre de lignes par client (troncature au p99)")
    plt.ylabel("Nombre de clients")
    plt.title("Distribution du volume d'achats par client")
    plt.tight_layout()
    plt.savefig(FIG / "phase2_hist_volume_par_client.png", dpi=150)
    plt.close()

    qty_line = clean_df["Quantity"]
    q99 = float(qty_line.quantile(0.999))
    b2b_flag = clean_df.groupby("CustomerID").agg(
        max_q=("Quantity", "max"),
        sum_q=("Quantity", "sum"),
        revenue=("LineTotal", "sum"),
    )
    thr_rev = float(b2b_flag["revenue"].quantile(0.995))
    thr_sumq = float(b2b_flag["sum_q"].quantile(0.995))
    candidats = b2b_flag[(b2b_flag["revenue"] >= thr_rev) | (b2b_flag["sum_q"] >= thr_sumq) | (b2b_flag["max_q"] >= q99)]
    candidats = candidats.sort_values("revenue", ascending=False).head(200)
    candidats.reset_index().to_csv(p2 / "candidats_volume_atypique.csv", index=False, encoding="utf-8-sig")

    num = clean_df[["Quantity", "UnitPrice", "LineTotal"]].sample(min(len(clean_df), 150_000), random_state=42)
    corr = num.corr()
    plt.figure(figsize=(5, 4))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="vlag", vmin=-1, vmax=1)
    plt.title("Corrélations (échantillon lignes propres)")
    plt.tight_layout()
    plt.savefig(FIG / "phase2_correlation_heatmap.png", dpi=150)
    plt.close()

    synthese = {
        "lignes_brutes": int(len(raw)),
        "lignes_apres_nettoyage": int(len(clean_df)),
        "clients_uniques_nettoyes": int(clean_df["CustomerID"].nunique()),
        "pct_customer_id_manquant_brut": round(miss_cust, 2),
        "lignes_annulation_C": n_cancel,
        "lignes_prix_negatif_brut": neg_price,
        "lignes_quantite_non_positive_brut": neg_qty,
        "ca_total_nettoye": float(clean_df["LineTotal"].sum()),
        "pays_distincts": int(clean_df["Country"].nunique()),
        "top3_pays_ca": top_countries.head(3)[["Country", "ca"]].to_dict(orient="records"),
        "seuil_quantite_p999": q99,
        "nb_clients_flag_volume_atypique": int(len(candidats)),
    }
    (p2 / "phase2_synthese.json").write_text(json.dumps(synthese, indent=2), encoding="utf-8")


def compute_rfm(df: pd.DataFrame) -> pd.DataFrame:
    agg = (
        df.groupby("CustomerID", as_index=False)
        .agg(
            Recency_days=("InvoiceDate", lambda s: (REFERENCE_DATE - s.max()).days),
            Frequency=("InvoiceNo", "nunique"),
            Monetary=("LineTotal", "sum"),
        )
    )
    return agg


def elbow_silhouette(X: np.ndarray, k_min=2, k_max=10):
    inertias = []
    sils = []
    ks = list(range(k_min, k_max + 1))
    for k in ks:
        km = KMeans(n_clusters=k, random_state=42, n_init="auto")
        km.fit(X)
        inertias.append(float(km.inertia_))
        sils.append(float(silhouette_score(X, km.labels_)))
    return ks, inertias, sils


def assign_segment_names(rfm: pd.DataFrame) -> pd.DataFrame:
    """Nomme chaque cluster à partir des moyennes RFM (interprétation métier)."""
    prof = (
        rfm.groupby("cluster", as_index=False)[["Recency_days", "Frequency", "Monetary"]]
        .mean()
        .sort_values(
            ["Monetary", "Frequency", "Recency_days"],
            ascending=[False, False, True],
        )
        .reset_index(drop=True)
    )
    labels_pool = [
        "Champions",
        "Fidèles haute valeur",
        "Clients actifs",
        "Nouveaux / potentiel",
        "À risque / en sommeil",
        "Perdus / faible valeur",
        "Segment complémentaire",
        "Segment complémentaire 2",
        "Segment complémentaire 3",
        "Segment complémentaire 4",
    ]
    cluster_to_name = {}
    for i, row in prof.iterrows():
        cid = int(row["cluster"])
        cluster_to_name[cid] = labels_pool[i] if i < len(labels_pool) else f"Cluster {cid}"
    out = rfm.copy()
    out["segment_nom"] = out["cluster"].map(cluster_to_name)
    return out


def main():
    data_path = resolve_data_path()
    raw = load_transactions(data_path)
    clean_df = clean(raw)
    export_phase2_eda(raw, clean_df)
    rfm = compute_rfm(clean_df)

    rfm["log_F"] = np.log1p(rfm["Frequency"])
    rfm["log_M"] = np.log1p(rfm["Monetary"].clip(lower=0))

    feat_cols = ["Recency_days", "log_F", "log_M"]
    X = rfm[feat_cols].values
    scaler = StandardScaler()
    Xs = scaler.fit_transform(X)

    ks, inertias, sils = elbow_silhouette(Xs, 2, 10)
    preferred = [k for k in ks if 4 <= k <= 6]
    if preferred:
        best_k = int(max(preferred, key=lambda k: sils[ks.index(k)]))
    else:
        best_k = int(ks[int(np.argmax(sils))])
    km = KMeans(n_clusters=best_k, random_state=42, n_init="auto")
    rfm["cluster"] = km.fit_predict(Xs)
    rfm = assign_segment_names(rfm)

    cluster_profiles = (
        rfm.groupby(["cluster", "segment_nom"])[["Recency_days", "Frequency", "Monetary"]]
        .mean()
        .reset_index()
        .sort_values("Monetary", ascending=False)
    )
    cluster_profiles.to_csv(OUT / "profils_clusters.csv", index=False, encoding="utf-8-sig")

    plt.figure(figsize=(8, 4))
    plt.plot(ks, inertias, marker="o")
    plt.xlabel("k")
    plt.ylabel("Inertie")
    plt.title("Méthode du coude (K-means)")
    plt.tight_layout()
    plt.savefig(FIG / "coude_inertie.png", dpi=150)
    plt.close()

    plt.figure(figsize=(8, 4))
    plt.plot(ks, sils, marker="o", color="darkgreen")
    plt.xlabel("k")
    plt.ylabel("Score silhouette")
    plt.title("Silhouette moyenne par k")
    plt.tight_layout()
    plt.savefig(FIG / "silhouette_par_k.png", dpi=150)
    plt.close()

    plt.figure(figsize=(9, 5))
    sns.scatterplot(
        data=rfm,
        x="Recency_days",
        y="Monetary",
        hue="segment_nom",
        alpha=0.35,
        linewidth=0,
    )
    plt.yscale("log")
    plt.title("Clients : récence vs montant (échelle log)")
    plt.tight_layout()
    plt.savefig(FIG / "scatter_recence_monetary.png", dpi=150)
    plt.close()

    rfm.to_csv(OUT / "clients_rfm_clusters.csv", index=False, encoding="utf-8-sig")

    geo = (
        clean_df.merge(rfm[["CustomerID", "cluster", "segment_nom"]], on="CustomerID")
        .groupby(["Country", "cluster", "segment_nom"], as_index=False)
        .agg(clients=("CustomerID", "nunique"))
    )
    geo.to_csv(OUT / "pays_cluster_clients.csv", index=False, encoding="utf-8-sig")

    monthly = clean_df.copy()
    monthly["ym"] = monthly["InvoiceDate"].dt.to_period("M").astype(str)
    val_seg = (
        monthly.merge(rfm[["CustomerID", "cluster", "segment_nom"]], on="CustomerID")
        .groupby(["ym", "cluster", "segment_nom"], as_index=False)
        .agg(revenue=("LineTotal", "sum"))
    )
    val_seg.to_csv(OUT / "ca_mensuel_par_cluster.csv", index=False, encoding="utf-8-sig")

    pareto = rfm.sort_values("Monetary", ascending=False).reset_index(drop=True)
    pareto["cum_ca_pct"] = pareto["Monetary"].cumsum() / pareto["Monetary"].sum() * 100
    pareto["cum_clients_pct"] = (np.arange(len(pareto)) + 1) / len(pareto) * 100
    pareto.to_csv(OUT / "pareto_clients.csv", index=False, encoding="utf-8-sig")

    top20_ca = pareto["Monetary"].head(int(len(pareto) * 0.2)).sum() / pareto["Monetary"].sum() * 100

    meta = {
        "fichier_donnees": data_path.name,
        "n_transactions_raw": int(len(raw)),
        "n_transactions_clean": int(len(clean_df)),
        "n_clients": int(rfm["CustomerID"].nunique()),
        "reference_date": str(REFERENCE_DATE.date()),
        "k_range": [min(ks), max(ks)],
        "inertias": {str(k): v for k, v in zip(ks, inertias)},
        "silhouettes": {str(k): v for k, v in zip(ks, sils)},
        "k_choisi": best_k,
        "silhouette_k_choisi": float(sils[ks.index(best_k)]),
        "pct_ca_top20pct_clients": float(top20_ca),
    }
    (OUT / "resume_modele.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")

    print("OK — sorties dans", OUT)
    print(json.dumps(meta, indent=2))


if __name__ == "__main__":
    main()
