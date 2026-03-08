
DeFi Quant Platform

Components

backend/
Python strategy server using DefiLlama API

frontend/
Simple dashboard with wallet connect

contracts/
Example smart contract executor

Run Backend

cd backend
pip install -r requirements.txt
python -m api.server

Access Frontend

Option 1: Open frontend/index.html in browser directly

Option 2: Access via HTTP server
- Open http://127.0.0.1:5000/ in browser

Connect wallet (MetaMask / Rabby)

The backend suggests the best Uniswap pool based on APY.
