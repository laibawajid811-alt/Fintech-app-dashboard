import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="BarakahPath Robo-Advisor Prototype", layout="wide")

st.title("BarakahPath — Robo-Advisory Prototype")
st.caption("Educational prototype for coursework — not financial or investment advice.")

# Sidebar controls (3+ interactive inputs + multi-section navigation)
st.sidebar.header("Navigation")
section = st.sidebar.radio(
    "Section",
    ["Portfolio & Projection", "Revenue Simulator", "Model Assumptions"],
)

st.sidebar.header("Investor Inputs")
initial_deposit = st.sidebar.number_input(
    "Initial Deposit (PKR)", min_value=0, max_value=5_000_000, value=100_000, step=10_000
)
monthly_contrib = st.sidebar.slider(
    "Monthly Contribution (PKR)", min_value=0, max_value=250_000, value=25_000, step=5_000
)
risk_profile = st.sidebar.selectbox(
    "Risk Profile", ["Conservative", "Balanced", "Growth"]
)
horizon_years = st.sidebar.slider("Horizon (Years)", min_value=1, max_value=20, value=5)
aum_fee_pct = st.sidebar.slider(
    "Annual Advisory Fee (%)", min_value=0.0, max_value=2.0, value=0.60, step=0.05
)

PROFILES = {
    "Conservative": {"Money Market": 0.65, "Sukuk / Fixed": 0.25, "Equity / ETF": 0.10, "exp_return": 0.11},
    "Balanced": {"Money Market": 0.35, "Sukuk / Fixed": 0.25, "Equity / ETF": 0.40, "exp_return": 0.14},
    "Growth": {"Money Market": 0.15, "Sukuk / Fixed": 0.15, "Equity / ETF": 0.70, "exp_return": 0.17},
}

cfg = PROFILES[risk_profile]
net_annual_rate = max(0.0, cfg["exp_return"] - (aum_fee_pct / 100.0))
monthly_rate = net_annual_rate / 12.0

# Simulate monthly compounding
months = horizon_years * 12
balances = []
contributions = []
bal = float(initial_deposit)
contrib = float(monthly_deposit := initial_deposit)

for m in range(1, months + 1):
    bal = bal * (1.0 + monthly_rate) + monthly_contrib
    contrib += monthly_contrib
    if m % 12 == 0:
        balances.append(round(bal, 2))
        contributions.append(round(contrib, 2))

df_proj = pd.DataFrame(
    {
        "Year": list(range(1, horizon_years + 1)),
        "Projected Value (PKR)": balances,
        "Total Contributed (PKR)": contributions,
    }
).set_index("Year")

if section == "Portfolio & Projection":
    col1, col2 = st.columns([1, 2])
    with col1:
        st.subheader("Target Allocation")
        alloc_df = pd.DataFrame(
            {
                "Asset Class": ["Money Market", "Sukuk / Fixed", "Equity / ETF"],
                "Weight": [cfg["Money Market"], cfg["Sukuk / Fixed"], cfg["Equity / ETF"]],
            }
        )
        st.dataframe(alloc_df, hide_index=True, use_container_width=True)
        st.metric("Ending Balance (Est.)", f"PKR {balances[-1]:,.0f}")
    with col2:
        st.subheader("Wealth Trajectory (Simulated)")
        st.line_chart(df_proj)

elif section == "Revenue Simulator":
    st.subheader("Platform Revenue & Cost Simulation")
    active_users = st.slider("Active Users", 500, 50_000, 5_000, step=500)
    avg_balance = st.number_input("Avg Balance / User (PKR)", 50_000, 2_000_000, 250_000, step=25_000)
    monthly_cost_per_user = st.number_input("Direct Cost / User / Month (PKR)", 0, 1_000, 45, step=5)

    total_aum = active_users * avg_balance
    annual_gross_rev = total_aum * (aum_fee_pct / 100.0)
    annual_direct_cost = active_users * monthly_cost_per_user * 12
    gross_margin = annual_gross_rev - annual_direct_cost

    c1, c2, c3 = st.columns(3)
    c1.metric("Simulated AUM", f"PKR {total_aum:,.0f}")
    c2.metric("Annual Fee Revenue", f"PKR {annual_gross_rev:,.0f}")
    c3.metric("Gross Contribution", f"PKR {gross_margin:,.0f}")

else:
    st.subheader("Simulated Parameters & Disclaimer")
    st.write(
        "Uses deterministic nominal return assumptions for classroom demonstration. "
        "Replace synthetic rates with backtested CSV series in your GitHub repo if desired."
    )
    st.info("Educational prototype only — not licensed investment advice.")
