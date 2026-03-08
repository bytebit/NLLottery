
import numpy as np

def score_pools(df):
    df = df.copy()
    df["score"] = df["apy"] * np.log(df["tvlUsd"])
    return df.sort_values("score", ascending=False)

def select_best_pool(df):
    if len(df) == 0:
        return None
    return df.iloc[0]
