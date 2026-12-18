import base64
import json
import os
import time
import requests
from urllib.parse import urlencode
from eth_account import Account
from eth_account.messages import encode_typed_data

class SECRatioClient:
    def __init__(self, agent_private_key: str, api_base_url: str = "https://mtbandy--sec-ratio-engine-serve-app.modal.run"):
        if not agent_private_key.startswith("0x"):
            agent_private_key = "0x" + agent_private_key
        self.account = Account.from_key(agent_private_key)
        self.base_url = api_base_url.rstrip("/")

    def get_ratios(self, ticker: str, stock_price: float) -> dict:
        url = f"{self.base_url}/ratios?{urlencode({'ticker': ticker, 'price': stock_price})}"
        
        # 1. Initial Request
        res = requests.get(url)
        if res.status_code == 200:
            return res.json()
        
        # 2. Handle 402 Payment Challenge
        if res.status_code == 402:
            challenge_header = res.headers.get("PAYMENT-REQUIRED")
            if not challenge_header:
                try:
                    challenge = res.json()
                except Exception:
                    raise Exception("Missing PAYMENT-REQUIRED challenge in 402 response.")
            else:
                challenge = json.loads(base64.b64decode(challenge_header).decode("utf-8"))
            
            terms = challenge["accepts"][0]

            # 3. Build EIP-712 Typed Data for Base USDC Permitted Transfer
            domain = {
                "name": terms["extra"]["name"],
                "version": terms["extra"]["version"],
                "chainId": 8453,  # Base Mainnet
                "verifyingContract": terms["asset"]
            }

            types = {
                "TransferWithAuthorization": [
                    {"name": "from", "type": "address"},
                    {"name": "to", "type": "address"},
                    {"name": "value", "type": "uint256"},
                    {"name": "validAfter", "type": "uint256"},
                    {"name": "validBefore", "type": "uint256"},
                    {"name": "nonce", "type": "bytes32"}
                ]
            }

            now = int(time.time())
            nonce = "0x" + os.urandom(32).hex()
            valid_before = now + terms.get("maxTimeoutSeconds", 60) + 300

            # EIP-712 message dict uses numeric values for signing
            signing_message = {
                "from": self.account.address,
                "to": terms["payTo"],
                "value": int(terms["amount"]),
                "validAfter": 0,
                "validBefore": valid_before,
                "nonce": nonce
            }

            signable_msg = encode_typed_data(domain_data=domain, message_types=types, message_data=signing_message)
            signed = self.account.sign_message(signable_msg)
            
            sig_hex = signed.signature.hex()
            if not sig_hex.startswith("0x"):
                sig_hex = "0x" + sig_hex

            # JSON wire payload schema requires string representations for uint256 values
            json_authorization = {
                "from": self.account.address,
                "to": terms["payTo"],
                "value": str(terms["amount"]),
                "validAfter": "0",
                "validBefore": str(valid_before),
                "nonce": nonce
            }

            # 4. Standard x402 v2 Payment Signature Payload
            payment_payload = {
                "x402Version": 2,
                "scheme": terms.get("scheme", "exact"),
                "network": terms.get("network", "eip155:8453"),
                "accepted": terms,
                "payload": {
                    "authorization": json_authorization,
                    "signature": sig_hex
                }
            }

            encoded_sig = base64.b64encode(json.dumps(payment_payload).encode("utf-8")).decode("utf-8")

            # 5. Resend Request with Signature
            paid_res = requests.get(url, headers={"PAYMENT-SIGNATURE": encoded_sig})
            if paid_res.status_code == 200:
                return paid_res.json()
            else:
                raise Exception(f"Payment failed ({paid_res.status_code}): {paid_res.text}")

        raise Exception(f"API Error ({res.status_code}): {res.text}")