import requests
import pandas as pd
import numpy as np

API = "https://yields.llama.fi/pools"

def get_pools():
    r = requests.get(API)
    data = r.json()["data"]
    df = pd.DataFrame(data)
    return df

def filter_pools(df):

    df = df[
        (df["chain"].isin(["Arbitrum","Base"])) &
        (df["project"].str.contains("uniswap")) &
        (df["tvlUsd"] > 5_000_000) &
        (df["apy"] > 5)
    ]

    df = df.sort_values("apy", ascending=False)

    return df


df = get_pools()
top_pools = filter_pools(df)

print(top_pools[[
    "chain",
    "project",
    "symbol",
    "apy",
    "tvlUsd"
]].head(10))

# 计算评分并找到最佳池
top_pools["score"] = top_pools["apy"] * np.log(top_pools["tvlUsd"])
best_pool = top_pools.sort_values("score", ascending=False).iloc[0]

print("\n最佳池:")
print(best_pool)