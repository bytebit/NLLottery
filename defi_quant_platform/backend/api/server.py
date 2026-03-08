
from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import os
from data.defillama import fetch_pools
from strategy.apy_strategy import score_pools, select_best_pool

# 获取前端目录路径
frontend_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'frontend')

app = Flask(__name__)
CORS(app)  # 启用CORS支持

@app.route("/best_pool")
def best_pool():
    df = fetch_pools()
    df = df[df["project"].str.contains("uniswap", na=False)]
    df = df[df["tvlUsd"] > 5000000]
    df = df[df["apy"] > 5]

    df = score_pools(df)
    best = select_best_pool(df)

    if best is None:
        return jsonify({"error": "no pool found"})

    return jsonify({
        "symbol": best["symbol"],
        "apy": float(best["apy"]),
        "tvl": float(best["tvlUsd"]),
        "chain": best["chain"]
    })

@app.route("/")
def index():
    return send_from_directory(frontend_dir, 'index.html')

@app.route("/frontend/<path:filename>")
def serve_frontend(filename):
    return send_from_directory(frontend_dir, filename)

@app.route("/index.html")
def serve_index():
    return send_from_directory(frontend_dir, 'index.html')

if __name__ == "__main__":
    app.run(port=5000)
