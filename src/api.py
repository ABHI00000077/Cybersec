from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from src.trie_engine import CivicShieldTrie
from src.ledger import SecureLedger
from src.crypto_verify import CryptoVerifier

app = FastAPI(title="CivicShield Security Core", version="1.0.0")

trie = CivicShieldTrie()
ledger = SecureLedger()

# Seed mock threat data
trie.insert_blocked_domain("malicious-domain.xyz", "Phishing C2")
trie.insert_blocked_domain("ransomware-gateway.cc", "Malware payload")

class QueryDomain(BaseModel):
    domain: str

class BroadcastMessage(BaseModel):
    message: str
    signature: str
    public_key: int

@app.post("/check-domain")
def check_domain(payload: QueryDomain):
    blocked, category = trie.check_domain(payload.domain)
    if blocked:
        ledger.add_record({"event": "BLOCKED_ACCESS", "domain": payload.domain, "reason": category})
        return {"status": "BLOCKED", "category": category}
    return {"status": "ALLOWED"}

@app.post("/verify-broadcast")
def verify_broadcast(payload: BroadcastMessage):
    is_valid = CryptoVerifier.verify_message(payload.message, payload.signature, payload.public_key)
    if is_valid:
        ledger.add_record({"event": "VERIFIED_BROADCAST", "message": payload.message})
        return {"status": "VERIFIED", "broadcast": payload.message}
    raise HTTPException(status_code=401, detail="Invalid Cryptographic Signature")

@app.get("/ledger-audit")
def get_ledger():
    return [{"index": b.index, "timestamp": b.timestamp, "data": b.data, "hash": b.hash, "prev_hash": b.previous_hash} for b in ledger.chain]
