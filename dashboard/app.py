import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.set_page_config(page_title="CivicShield Terminal", page_icon="🛡️", layout="wide")
st.title("🛡️ CivicShield: Decentralized Security Terminal")
st.markdown("### Under-the-Radar Niche Threat Monitoring Network")

col1, col2 = st.columns(2)

with col1:
    st.subheader("🌐 Real-time Core DNS Query Filter")
    input_domain = st.text_input("Analyze outbound packet routing domain name:", "malicious-domain.xyz")
    if st.button("Query DNS Interface"):
        try:
            res = requests.post(f"{API_URL}/check-domain", json={"domain": input_domain})
            if res.status_code == 200:
                status = res.json()["status"]
                if status == "BLOCKED":
                    st.error(f"🚨 BLOCKED ACCESS: Flagged as {res.json()['category']}")
                else:
                    st.success("✅ ALLOWED: Safe routing profile verified.")
        except Exception:
            st.warning("Please ensure the FastAPI backend server is running on Port 8000 first!")

with col2:
    st.subheader("🔑 Asymmetric Broadcast Verification")
    broadcast_msg = st.text_area("Emergency Message Payload:", "SYS_ALERT: Evacuate Sector 4.")
    sig = st.text_input("Enter SHA-256 Hex Signature:", "218fa65582f3...")
    pub_k = st.number_input("Public Authentication Key Match:", value=101)
    if st.button("Authorize Broadcast"):
        try:
            res = requests.post(f"{API_URL}/verify-broadcast", json={"message": broadcast_msg, "signature": sig, "public_key": pub_k})
            if res.status_code == 200:
                st.success("📶 Broadcast verified and published to local switches.")
            else:
                st.error("❌ Rejected: Verification signature mismatch.")
        except Exception:
            st.warning("Please ensure the FastAPI backend server is running on Port 8000 first!")

st.markdown("---")
st.subheader("📦 Auditable Cryptographic Ledger (Dynamic Blockchain Ledger)")
if st.button("Reload System Ledger Trails"):
    try:
        res = requests.get(f"{API_URL}/ledger-audit")
        if res.status_code == 200:
            st.write(res.json())
    except Exception:
        st.warning("Please ensure the FastAPI backend server is running on Port 8000 first!")
