"""Rebuild the train/test split of the May 2026 version of HRI-BloomBench-24.

The procedure is the group split of cell 14 in HRI_BloomBench24_Benchmark.ipynb:
deduplicate sentences, group them by first word + knowledge dimension, then draw
20% of the groups as the test set with numpy seed 42 + attempt, for up to 40
attempts, stopping at the first draw whose test set covers all 24 labels.

On the May data no draw covers all 24 labels, so the loop runs to its last
attempt (seed 81). That draw gives 162,340 train / 41,660 test sentences
(41 of 205 groups held out; 16 of 24 labels appear in the test set).

Usage:
    python make_split_may2026.py HRI_BloomBench24_Dataset.csv may2026_split.csv
"""
import sys

import numpy as np
import pandas as pd

SEED = 42
ATTEMPTS = 40


def main(csv_in: str, csv_out: str) -> None:
    df = pd.read_csv(csv_in)
    df_u = df.drop_duplicates(subset=["sentence"]).reset_index(drop=True).copy()
    df_u["verb"] = df_u["sentence"].str.split().str[0].str.lower()
    df_u["group"] = df_u["verb"] + "__" + df_u["knowledge_dimension"]

    groups = df_u["group"].unique()
    n_test = max(int(len(groups) * 0.20), 1)
    for attempt in range(ATTEMPTS):
        np.random.seed(SEED + attempt)
        test_grps = set(np.random.choice(groups, size=n_test, replace=False))
        if df_u[df_u["group"].isin(test_grps)]["label"].nunique() == 24:
            break

    df_u["split"] = np.where(df_u["group"].isin(test_grps), "test", "train")
    df_u[["id", "group", "split"]].to_csv(csv_out, index=False)

    counts = df_u["split"].value_counts()
    print(f"seed {SEED + attempt}: {len(groups)} groups, {n_test} held out")
    print(f"train {counts['train']:,}  test {counts['test']:,}")
    print(f"labels in test: {df_u[df_u['split'] == 'test']['label'].nunique()}/24")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
