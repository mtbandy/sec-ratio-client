# SEC Financial Ratio Engine - Python SDK (x402)

Python client library for querying real-time SEC EDGAR XBRL financial ratios, monetized via the x402 v2 payment protocol on Base Mainnet.

## Installation & Dependencies

Ensure your environment has the required cryptography and HTTP libraries:

```bash
pip install requests eth-account
```

Copy `sec_agent_client.py` directly into your AI agent project directory.

## Available Calculated Metrics

Each request returns standard financial ratios along with raw underlying figures and SEC EDGAR filing accession numbers (`accn`) for auditability:

| Ratio Key | Description | Metric Formula / Inputs |
| :--- | :--- | :--- |
| `price_to_earnings_ttm` | P/E Ratio | Price / TTM Diluted EPS |
| `price_to_operating_cash_flow_ttm` | P/OCF Ratio | Market Cap / TTM Operating Cash Flow |
| `price_to_free_cash_flow_ttm` | P/FCF Ratio | Market Cap / (TTM OCF - TTM CapEx) |
| `price_to_book_mrq` | P/B Ratio | Market Cap / MRQ Stockholders' Equity |
| `ev_to_ebitda_ttm` | EV/EBITDA | Enterprise Value / (TTM EBIT + TTM D&A) |
| `roic_ttm_pct` | ROIC (%) | (NOPAT / Invested Capital) * 100 |
| `debt_to_equity_mrq` | Debt-to-Equity | Total Debt / MRQ Stockholders' Equity |
| `current_ratio_mrq` | Current Ratio | MRQ Current Assets / MRQ Current Liabilities |
| `interest_coverage_ttm` | Interest Coverage | TTM EBIT / TTM Interest Expense |

## Quickstart Usage

```python
from sec_agent_client import SECRatioClient

# Initialize client with an agent private key holding Base USDC
client = SECRatioClient(agent_private_key="0xYOUR_AGENT_PRIVATE_KEY")

# Query SEC ratios for Apple Inc.
data = client.get_ratios(ticker="AAPL", stock_price=225.50)

print("P/E Ratio:", data["ratios"]["price_to_earnings_ttm"])
print("ROIC:", data["ratios"]["roic_ttm_pct"])
print("Audit Filing Accn:", data["audit_trail"]["filings"]["book_value"])
```

## API Specifications

* **Live API Base:** `https://mtbandy--sec-ratio-engine-serve-app.modal.run`
* **Agent Card Manifest:** `https://mtbandy--sec-ratio-engine-serve-app.modal.run/.well-known/agent-card.json`
* **Network:** Base Mainnet (`eip155:8453`)
* **Price:** $0.003 USDC / request
* **PayTo Receiver:** `0xb32E6b14B706bC64ec7A67285973c4556e97A8e6`
* **USDC Asset Address:** `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`

**Disclaimer**
This API provides automated calculations of public SEC XBRL filing data for computational and informational purposes only. It does not constitute investment, financial, tax, or legal advice.
