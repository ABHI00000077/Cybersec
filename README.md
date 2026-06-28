# CivicShield: Zero-Trust Community DNS Defender

### Architecture Specifications
- **Trie Engine (`src/trie_engine.py`)**: Optimized prefix data structure implementing Longest Prefix Matching (LPM) algorithms.
- **Cryptographic Ledger (`src/ledger.py`)**: Tamperproof transaction auditing running SHA-256 block hashing blocks.
- **FastAPI Framework (`src/api.py`)**: High-performance backend hosting API endpoints.
- **Streamlit Interface (`dashboard/app.py`)**: Visual administrative system monitoring queries and broadcast triggers.

### Steps to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt