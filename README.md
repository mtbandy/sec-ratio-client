# SEC Financial Ratio Engine - Python Client (x402)

Official Python SDK for querying real-time SEC EDGAR XBRL financial ratios monetized via the x402 v2 protocol on Base Mainnet.

## Installation & Dependencies

Ensure your Python environment has the necessary cryptography and HTTP dependencies installed:

```bash
pip install requests eth-account
```

Copy `sec_agent_client.py` directly into your AI agent project directory.

## Quickstart Usage

```python
from sec_agent_client import SECRatioClient

# Initialize client using an agent private key holding Base USDC
client = SECRatioClient(agent_private_key="0xYOUR_AGENT_PRIVATE_KEY")

# Query SEC ratios for Apple Inc.
data = client.get_ratios(ticker="AAPL", stock_price=225.50)

print("P/E Ratio:", data["ratios"]["price_to_earnings_ttm"])
print("ROIC:", data["ratios"]["roic_ttm_pct"])
print("Audit Filing Accn:", data["audit_trail"]["filings"]["book_value"])
```

## API Specifications

* **Live API Endpoint:** `https://mtbandy--sec-ratio-engine-serve-app.modal.run`
* **Agent Card Manifest:** `https://mtbandy--sec-ratio-engine-serve-app.modal.run/.well-known/agent-card.json`
* **Settlement Network:** Base Mainnet (`eip155:8453`)
* **Price:** $0.003 USDC per request
* **PayTo Receiver:** `0xb32E6b14B706bC64ec7A67285973c4556e97A8e6`
* **USDC Token Address:** `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`
