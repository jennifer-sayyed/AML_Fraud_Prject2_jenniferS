import streamlit as st
import requests
import json

# ✅ Page Config
st.set_page_config(page_title="AML Co-Pilot", layout="wide")

# ✅ Title
st.title("💰 AML & Fraud Detection Co-Pilot")

st.markdown("Analyze transactions for fraud, sanctions, and generate SAR reports.")

# ✅ Input Section
st.subheader("📥 Enter Transaction Data (JSON)")

default_data = """[
  {
    "transaction_id": "TXN6001",
    "sender": "Ali Khan",
    "receiver": "Global Trading LLC",
    "amount": 20000,
    "country": "UAE",
    "timestamp": "2025-06-20"
  },
  {
    "transaction_id": "TXN6002",
    "sender": "John Doe",
    "receiver": "Alice",
    "amount": 500,
    "country": "India",
    "timestamp": "2025-06-20"
  }
]"""

input_data = st.text_area(
    "Paste your transaction JSON here:",
    value=default_data,
    height=250
)

# ✅ Analyze Button
if st.button("🔍 Analyze Transactions"):

    # ✅ Validate JSON Input
    try:
        transactions = json.loads(input_data)
    except Exception as e:
        st.error("❌ Invalid JSON format. Please check your input.")
        st.stop()

    # ✅ API Call
    try:
        response = requests.post(
            "http://127.0.0.1:8000/analyze",
            json={"transactions": transactions}
        )

        if response.status_code != 200:
            st.error(f"❌ API Error: {response.status_code}")
            st.stop()

        result = response.json()

    except Exception as e:
        st.error("❌ Could not connect to backend. Is FastAPI running?")
        st.stop()

    # ✅ Output Section
    st.success("✅ Analysis Completed!")

    col1, col2 = st.columns(2)

    # ✅ Analysis
    with col1:
        st.subheader("🧠 AI Analysis")
        st.write(result.get("analysis", "No analysis available"))

    # ✅ Flagged Transactions
    with col2:
        st.subheader("🚨 Flagged Transactions")
        flagged = result.get("flagged_transactions", [])
        if flagged:
            for txn in flagged:
                st.warning(f"⚠️ {txn}")
        else:
            st.success("✅ No suspicious transactions detected")

    # ✅ SAR Report
    st.subheader("📄 SAR Report")
    st.write(result.get("sar", "No SAR generated"))

    # ✅ Show Raw JSON (Expandable)
    with st.expander("🔎 View Raw Response"):
        st.json(result)