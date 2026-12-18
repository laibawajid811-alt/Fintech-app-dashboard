import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="RizqPool P2P Lending Engine", layout="wide")

st.title("RizqPool — P2P Lending Marketplace")

st.sidebar.header("Navigation")
view = st.sidebar.radio(
    "View",
    ["Loan Pool & Matching", "Marketplace Revenue", "Risk & Credit Table"],
)

st.sidebar.header("Pool Parameters")
loan_amount = st.sidebar.number_input(
    "Loan Principal (PKR)", min_value=25_000, max_value=2_500_000, value=200_000, step=25_000
)
tenure_months = st.sidebar.slider("Tenure (Months)", min_value=3, max_value=24, value=12)
risk_tier = st.sidebar.selectbox("Risk Tier", ["Tier A (Low)", "Tier B (Medium)", "Tier C (Higher)"])
origination_pct = st.sidebar.slider("Origination Fee (%)", min_value=0.5, max_value=6.0, value=2.5, step=0.5)
servicing_pct = st.sidebar.slider("Annual Servicing Fee (%)", min_value=0.2, max_value=3.0, value=1.0, step=0.2)

TIER_CFG = {
    "Tier A (Low)": {"gross_apr": 0.22, "pd": 0.025, "lgd": 0.55},
    "Tier B (Medium)": {"gross_apr": 0.28, "pd": 0.055, "lgd": 0.60},
    "Tier C (Higher)": {"gross_apr": 0.34, "pd": 0.095, "lgd": 0.65},
}

cfg = TIER_CFG[risk_tier]
expected_loss_rate = cfg["pd"] * cfg["lgd"]
net_lender_apr = max(0.0, cfg["gross_apr"] - servicing_pct / 100.0 - expected_loss_rate)

# Monthly amortizing payment schedule (illustrative)
r_m = cfg["gross_apr"] / 12.0
pmt = loan_amount * (r_m * (1 + r_m) ** tenure_months) / ((1 + r_m) ** tenure_months - 1)

schedule = []
bal = float(loan_amount)
for m in range(1, tenure_months + 1):
    interest = bal * r_m
    principal = min(bal, pmt - interest)
    bal = max(0.0, bal - principal)
    schedule.append({"Month": m, "Payment (PKR)": round(pmt, 0), "Remaining Balance (PKR)": round(bal, 0)})

df_sched = pd.DataFrame(schedule).set_index("Month")

if view == "Loan Pool & Matching":
    c1, c2, c3 = st.columns(3)
    c1.metric("Borrower Gross APR", f"{cfg['gross_apr']*100:.1f}%")
    c2.metric("Est. Loss Rate (PD×LGD)", f"{expected_loss_rate*100:.2f}%")
    c3.metric("Est. Net Lender Yield", f"{net_lender_apr*100:.2f}%")

    st.subheader("Amortization & Balance Curve")
    st.line_chart(df_sched["Remaining Balance (PKR)"])

elif view == "Marketplace Revenue":
    loans_per_month = st.slider("Funded Loans / Month", 10, 2_000, 250, step=10)
    direct_cost_per_loan = st.number_input("Direct Cost / Loan (PKR)", 0, 25_000, 2_600, step=200)

    orig_rev = loans_per_month * loan_amount * (origination_pct / 100.0)
    serv_rev_monthly = loans_per_month * loan_amount * (servicing_pct / 100.0) / 12.0
    total_rev = orig_rev + serv_rev_monthly
    total_cost = loans_per_month * direct_cost_per_loan
    net_contrib = total_rev - total_cost

    c1, c2, c3 = st.columns(3)
    c1.metric("Monthly Gross Revenue", f"PKR {total_rev:,.0f}")
    c2.metric("Monthly Direct Costs", f"PKR {total_cost:,.0f}")
    c3.metric("Monthly Contribution", f"PKR {net_contrib:,.0f}")

else:
    st.subheader("Simulated Borrower Cohorts")
    rng = np.random.default_rng(42)
    df_cohorts = pd.DataFrame(
        {
            "Pool_ID": [f"POOL-{i:03d}" for i in range(1, 9)],
            "Tier": rng.choice(["Tier A (Low)", "Tier B (Medium)", "Tier C (Higher)"], size=8),
            "Principal_PKR": rng.integers(75_000, 500_000, size=8),
            "Funded_Pct": np.round(rng.uniform(65, 100, size=8), 1),
            "Est_PD_Pct": np.round(rng.uniform(2.0, 10.0, size=8), 1),
        }
    )
    st.dataframe(df_cohorts, hide_index=True, use_container_width=True)
