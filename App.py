import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="PortfolioGuard PK", page_icon="🛡️", layout="wide")

# Simulated educational stock universe; not live PSX data.
STOCKS = pd.DataFrame({
    "Ticker": ["ALPHA", "BRAVO", "CHARLIE", "DELTA", "ECHO", "FOXTROT"],
    "Sector": ["Banking", "Fertilizer", "Energy", "Technology", "Consumer", "Cement"],
    "Expected annual return (%)": [16.0, 13.0, 18.0, 22.0, 12.0, 14.0],
    "Volatility / risk (%)": [24.0, 18.0, 30.0, 38.0, 16.0, 25.0],
    "Illustrative price (Rs.)": [125.0, 210.0, 95.0, 340.0, 150.0, 80.0],
})
STOCKS["Risk category"] = np.where(
    STOCKS["Volatility / risk (%)"] < 20, "Lower",
    np.where(STOCKS["Volatility / risk (%)"] < 30, "Moderate", "Higher")
)

st.title("🛡️ PortfolioGuard PK")
st.subheader("Understand portfolio risk. Diversify smarter.")
st.caption("Fintech course prototype | Robo-advisory & wealth-tech concept | Uses simulated data only")

st.info(
    "Educational prototype only. Figures are illustrative, not live PSX prices, "
    "investment recommendations, or financial advice. No trades or real money transactions are made."
)

tab1, tab2, tab3 = st.tabs(["📊 Portfolio Builder", "⚠️ Risk Analysis", "💼 Business Model"])

with tab1:
    st.header("Build a sample investment portfolio")
    left, right = st.columns(2)
    with left:
        budget = st.number_input("Investment budget (PKR)", min_value=1000, max_value=100000000,
                                 value=100000, step=5000)
        selected = st.multiselect("Choose sample stocks", STOCKS["Ticker"].tolist(),
                                  default=["ALPHA", "BRAVO", "DELTA"])
        risk_tolerance = st.select_slider("Your risk tolerance",
                                          options=["Conservative", "Moderate", "Aggressive"],
                                          value="Moderate")
    with right:
        years = st.slider("Investment horizon (years)", 1, 10, 3)
        allocation_method = st.selectbox("Allocation method", ["Equal allocation", "Risk-weighted allocation"])
        market_drop = st.slider("Stress-test market decline (%)", 0, 50, 20)

    if not selected:
        st.warning("Select at least one sample stock to build a portfolio.")
    else:
        portfolio = STOCKS[STOCKS["Ticker"].isin(selected)].copy()
        if allocation_method == "Equal allocation":
            portfolio["Weight"] = 1 / len(portfolio)
        else:
            # Lower-volatility stocks receive larger weights in this simple illustrative rule.
            inverse_risk = 1 / portfolio["Volatility / risk (%)"]
            portfolio["Weight"] = inverse_risk / inverse_risk.sum()

        portfolio["Investment (PKR)"] = portfolio["Weight"] * budget
        portfolio["Expected annual return (%)"] = portfolio["Expected annual return (%)"]
        portfolio["Expected annual gain (PKR)"] = (
            portfolio["Investment (PKR)"] * portfolio["Expected annual return (%)"] / 100
        )
        weighted_return = (portfolio["Weight"] * portfolio["Expected annual return (%)"]).sum()
        weighted_risk = np.sqrt((portfolio["Weight"] * portfolio["Volatility / risk (%)"] ** 2).sum())
        projected_value = budget * (1 + weighted_return / 100) ** years
        stress_loss = budget * market_drop / 100

        if risk_tolerance == "Conservative" and weighted_risk > 25:
            st.warning("Risk check: this selected portfolio has relatively high simulated volatility for a conservative profile.")
        elif risk_tolerance == "Aggressive":
            st.success("Aggressive profile selected. Review concentration and downside risk before making real decisions.")
        else:
            st.success("Portfolio simulation generated. Review the risk metrics before interpreting the projected return.")

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Budget", f"PKR {budget:,.0f}")
        c2.metric("Expected annual return", f"{weighted_return:.1f}%")
        c3.metric("Illustrative risk score", f"{weighted_risk:.1f}%")
        c4.metric(f"Projected value after {years} years", f"PKR {projected_value:,.0f}")

        st.subheader("Portfolio allocation")
        display = portfolio[["Ticker", "Sector", "Weight", "Investment (PKR)",
                            "Expected annual return (%)", "Volatility / risk (%)"]].copy()
        display["Weight"] = (display["Weight"] * 100).round(1).astype(str) + "%"
        st.dataframe(display, use_container_width=True, hide_index=True)
        st.bar_chart(portfolio.set_index("Ticker")["Investment (PKR)"])
        st.caption("Projection assumes a constant illustrative annual return and ignores taxes, fees, inflation, and changing market conditions.")

with tab2:
    st.header("Portfolio risk and downside analysis")
    st.write("This section uses a simple scenario-based stress test to demonstrate how a portfolio could respond to a market decline.")
    loss_pct = st.slider("Simulated market shock (%)", 0, 60, 25, key="risk_shock")
    test_amount = st.number_input("Portfolio value for stress test (PKR)", min_value=1000,
                                  max_value=100000000, value=100000, step=5000, key="stress_amount")
    potential_loss = test_amount * loss_pct / 100
    remaining_value = test_amount - potential_loss
    r1, r2, r3 = st.columns(3)
    r1.metric("Starting portfolio", f"PKR {test_amount:,.0f}")
    r2.metric("Potential simulated loss", f"PKR {potential_loss:,.0f}", delta=f"-{loss_pct}%")
    r3.metric("Value after shock", f"PKR {remaining_value:,.0f}")
    scenarios = pd.DataFrame({
        "Market decline": ["-10%", "-20%", "-30%", "-40%", "-50%"],
        "Portfolio value (PKR)": [test_amount * (1 - x / 100) for x in [10, 20, 30, 40, 50]]
    })
    st.subheader("Scenario table")
    st.dataframe(scenarios, use_container_width=True, hide_index=True)
    st.line_chart(scenarios.set_index("Market decline"))
    st.markdown("**Risk concepts demonstrated:** volatility, diversification, concentration risk, and downside scenario analysis.")
    st.caption("This simplified stress test assumes all selected assets fall by the same percentage. It is not a forecast or a full Value-at-Risk model.")

with tab3:
    st.header("PortfolioGuard PK revenue simulation")
    st.write("Illustrative subscription-based business model for the proposed platform.")
    subscribers = st.number_input("Number of premium users", min_value=0, max_value=1000000,
                                  value=1000, step=100)
    monthly_fee = st.number_input("Monthly subscription per user (PKR)", min_value=0,
                                  max_value=100000, value=300, step=50)
    monthly_operating_cost = st.number_input("Estimated monthly operating cost (PKR)",
                                             min_value=0, max_value=100000000,
                                             value=150000, step=10000)
    monthly_revenue = subscribers * monthly_fee
    monthly_profit = monthly_revenue - monthly_operating_cost
    annual_revenue = monthly_revenue * 12
    b1, b2, b3 = st.columns(3)
    b1.metric("Monthly revenue", f"PKR {monthly_revenue:,.0f}")
    b2.metric("Monthly operating cost", f"PKR {monthly_operating_cost:,.0f}")
    b3.metric("Estimated monthly surplus", f"PKR {monthly_profit:,.0f}")
    revenue_table = pd.DataFrame({
        "Metric": ["Monthly subscription revenue", "Annual subscription revenue",
                   "Monthly operating cost", "Monthly surplus / (deficit)"],
        "Amount (PKR)": [monthly_revenue, annual_revenue, monthly_operating_cost, monthly_profit]
    })
    st.dataframe(revenue_table, use_container_width=True, hide_index=True)
    st.bar_chart(revenue_table.set_index("Metric")["Amount (PKR)"])
    st.caption("Revenue and cost figures are assumptions for academic simulation, not actual company results.")

with st.sidebar:
    st.title("PortfolioGuard")
    st.write("A simulated portfolio risk and diversification tool for beginner investors.")
    st.markdown("**Core model:** Robo-advisory / wealth tech")
    st.markdown("**Prototype features:**")
    st.markdown("- Portfolio allocation")
    st.markdown("- Return projection")
    st.markdown("- Risk and stress test")
    st.markdown("- Subscription revenue model")
    st.divider()
    st.caption("All company names, prices, returns, and risk values are fictional sample data.")

