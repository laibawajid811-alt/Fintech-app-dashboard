
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# =========================================================
# PORTFOLIOGUARD PK | WEALTHOS
# =========================================================

st.set_page_config(
    page_title="PortfolioGuard PK | WealthOS",
    page_icon="📈",
    layout="wide"
)

# =========================================================
# DESIGN
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Manrope', sans-serif;
}

.stApp {
    background: #F4F7F5;
    color: #173C36;
}

[data-testid="stSidebar"] {
    background: #173C36;
}

[data-testid="stSidebar"] * {
    color: #F5F8F5 !important;
}

h1, h2, h3 {
    color: #173C36;
    font-weight: 800 !important;
}

.hero {
    background: linear-gradient(120deg, #173C36, #286B58);
    padding: 30px;
    border-radius: 22px;
    color: white;
    margin-bottom: 20px;
}

.hero h1 {
    color: white !important;
    font-size: 36px;
}

.hero p {
    color: #D5EEE4;
}

.metric {
    background: white;
    padding: 20px;
    border-radius: 18px;
    border: 1px solid #E1EBE5;
    min-height: 125px;
}

.metric-label {
    color: #75877D;
    font-size: 12px;
    font-weight: 700;
}

.metric-value {
    color: #173C36;
    font-size: 27px;
    font-weight: 800;
    margin-top: 8px;
}

.metric-note {
    color: #28A879;
    font-size: 12px;
    margin-top: 5px;
}

.panel {
    background: white;
    border: 1px solid #E1EBE5;
    padding: 22px;
    border-radius: 18px;
}

div.stButton > button {
    background: #28A879;
    color: white;
    font-weight: 800;
    border-radius: 11px;
    border: none;
    min-height: 42px;
}

div.stButton > button:hover {
    background: #173C36;
    color: white;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 15px;
    border-radius: 14px;
    border: 1px solid #E1EBE5;
}

.small {
    color: #75877D;
    font-size: 12px;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# SAMPLE ASSET UNIVERSE
# =========================================================

ASSETS = pd.DataFrame([
    ["PSX Equity Basket", "Equity", 0.16, 0.30, 0.45, "Illustrative equity basket"],
    ["Government Sukuk", "Fixed Income", 0.11, 0.08, 0.20, "Illustrative Sukuk exposure"],
    ["Money Market Fund", "Money Market", 0.10, 0.035, 0.15, "Illustrative money market exposure"],
    ["Gold", "Commodity", 0.12, 0.18, 0.25, "Illustrative gold exposure"],
    ["Listed REIT Basket", "Real Estate", 0.13, 0.20, 0.30, "Illustrative REIT exposure"],
    ["Islamic Equity Fund", "Equity", 0.15, 0.27, 0.43, "Illustrative Islamic equity exposure"],
    ["Cash Reserve", "Cash", 0.08, 0.01, 0.05, "Illustrative cash allocation"]
], columns=[
    "Asset", "Asset Class", "Expected Return",
    "Volatility", "Risk Score", "Description"
])

ASSET_NAMES = ASSETS["Asset"].tolist()

# Correlation assumptions between the seven sample asset classes.
CORR = np.array([
    [1.00, 0.15, 0.10, 0.05, 0.55, 0.90, 0.05],
    [0.15, 1.00, 0.65, 0.05, 0.10, 0.15, 0.40],
    [0.10, 0.65, 1.00, 0.00, 0.05, 0.10, 0.70],
    [0.05, 0.05, 0.00, 1.00, 0.15, 0.05, 0.00],
    [0.55, 0.10, 0.05, 0.15, 1.00, 0.50, 0.05],
    [0.90, 0.15, 0.10, 0.05, 0.50, 1.00, 0.05],
    [0.05, 0.40, 0.70, 0.00, 0.05, 0.05, 1.00]
])

RISK_FREE_RATE = 0.10  # Illustrative assumption, not a live rate.


# =========================================================
# FINANCIAL FUNCTIONS
# =========================================================

def money(value):
    return f"Rs. {value:,.0f}"


def percentage(value):
    return f"{value * 100:.2f}%"


def future_value(present_value, rate, years):
    return present_value * ((1 + rate) ** years)


def sip_future_value(monthly, annual_rate, years):
    n = years * 12
    r = annual_rate / 12

    if r == 0:
        return monthly * n

    return monthly * (((1 + r) ** n - 1) / r)


def required_sip(target, annual_rate, years):
    n = years * 12
    r = annual_rate / 12

    if n <= 0:
        return 0

    if r == 0:
        return target / n

    return target * r / ((1 + r) ** n - 1)


def inflation_adjusted(value, inflation, years):
    return value / ((1 + inflation) ** years)


def portfolio_metrics(weights, capital):
    weights = np.array(weights, dtype=float)

    returns = ASSETS["Expected Return"].values
    vols = ASSETS["Volatility"].values

    covariance = np.outer(vols, vols) * CORR

    expected_return = np.dot(weights, returns)

    variance = weights @ covariance @ weights
    volatility = np.sqrt(max(variance, 0))

    sharpe = (
        (expected_return - RISK_FREE_RATE) / volatility
        if volatility > 0 else 0
    )

    annual_value = capital * (1 + expected_return)
    var_95 = 1.645 * volatility * capital

    return {
        "return": expected_return,
        "volatility": volatility,
        "sharpe": sharpe,
        "annual_value": annual_value,
        "var": var_95,
        "covariance": covariance
    }


def monte_carlo(capital, annual_return, annual_volatility,
                years, simulations=500):

    np.random.seed(42)

    months = years * 12

    monthly_return = annual_return / 12
    monthly_volatility = annual_volatility / np.sqrt(12)

    random_returns = np.random.normal(
        monthly_return,
        monthly_volatility,
        size=(months, simulations)
    )

    paths = capital * np.cumprod(1 + random_returns, axis=0)

    paths = np.vstack([
        np.full(simulations, capital),
        paths
    ])

    return paths


def risk_assessment(horizon, loss_tolerance, experience,
                    income_stability):

    score = 0

    if horizon >= 10:
        score += 3
    elif horizon >= 5:
        score += 2
    else:
        score += 1

    score += loss_tolerance

    score += experience

    score += income_stability

    if score <= 5:
        profile = "Conservative"
        strategy = "Conservative"
    elif score <= 8:
        profile = "Moderate"
        strategy = "Balanced"
    else:
        profile = "Growth-oriented"
        strategy = "Growth"

    return score, profile, strategy


# =========================================================
# STRATEGY ALLOCATIONS
# =========================================================

STRATEGIES = {
    "Conservative": [10, 30, 30, 10, 5, 10, 5],
    "Balanced": [30, 20, 15, 10, 10, 10, 5],
    "Growth": [45, 10, 5, 10, 10, 15, 5],
    "Shariah-conscious illustrative": [0, 35, 10, 20, 10, 20, 5]
}

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("# 📈 PortfolioGuard")
    st.caption("WEALTHOS | SMARTER WEALTH DECISIONS")
    st.markdown("---")

    user = st.text_input("Investor name", "Investor")

    capital = st.number_input(
        "Investment capital (PKR)",
        min_value=1000,
        max_value=100000000,
        value=500000,
        step=10000
    )

    horizon = st.slider(
        "Investment horizon (years)",
        1, 30, 10
    )

    loss_tolerance = st.slider(
        "How comfortable are you with a temporary portfolio loss?",
        1, 4, 2,
        help="1 = Very uncomfortable; 4 = Comfortable with large fluctuations."
    )

    experience = st.slider(
        "Investment experience",
        0, 2, 1,
        help="0 = Beginner; 1 = Some experience; 2 = Experienced."
    )

    income_stability = st.slider(
        "Income stability",
        0, 1, 1,
        help="0 = Irregular; 1 = Relatively stable."
    )

    risk_score, risk_profile, suggested_strategy = risk_assessment(
        horizon,
        loss_tolerance,
        experience,
        income_stability
    )

    st.markdown("---")
    st.markdown("**YOUR RISK DNA**")
    st.metric("Risk assessment score", f"{risk_score}/10")
    st.success(risk_profile)

    st.caption("Educational prototype. No live investments.")


# =========================================================
# HEADER
# =========================================================

st.markdown(f"""
<div class="hero">
    <p>WELCOME TO PORTFOLIOGUARD WEALTHOS</p>
    <h1>Build wealth with greater awareness.</h1>
    <p>
    Welcome, {user}. Understand your risk, explore portfolios,
    and test your financial future.
    </p>
</div>
""", unsafe_allow_html=True)


# =========================================================
# NAVIGATION
# =========================================================

tabs = st.tabs([
    "🏠 Wealth Dashboard",
    "🧠 Robo-Advisor",
    "📊 Portfolio Builder",
    "⚡ Wealth Lab",
    "🎯 Goal Planner",
    "🔄 Rebalancer",
    "💡 Wealth Coach",
    "💼 Business Model"
])


# =========================================================
# 1. WEALTH DASHBOARD
# =========================================================

with tabs[0]:

    weights = np.array(
        STRATEGIES[suggested_strategy], dtype=float
    ) / 100

    metrics = portfolio_metrics(weights, capital)

    projected = future_value(
        capital,
        metrics["return"],
        horizon
    )

    real_value = inflation_adjusted(
        projected, 0.08, horizon
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Starting capital", money(capital))

    with c2:
        st.metric("Illustrative annual return",
                  percentage(metrics["return"]))

    with c3:
        st.metric("Portfolio volatility",
                  percentage(metrics["volatility"]))

    with c4:
        st.metric("Projected value",
                  money(projected))

    st.markdown("### Your wealth overview")

    col1, col2 = st.columns([1.2, 1])

    with col1:
        allocation = ASSETS[["Asset", "Asset Class"]].copy()
        allocation["Weight"] = weights * 100
        allocation["Amount"] = weights * capital

        fig = px.pie(
            allocation,
            values="Weight",
            names="Asset",
            hole=0.62,
            title="Suggested portfolio allocation"
        )

        fig.update_layout(
            paper_bgcolor="white",
            plot_bgcolor="white"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("#### Portfolio snapshot")

        st.metric(
            "Risk-adjusted return (Sharpe)",
            f"{metrics['sharpe']:.2f}"
        )

        st.metric(
            "Illustrative 95% one-year VaR",
            money(metrics["var"])
        )

        st.metric(
            "Inflation-adjusted future value",
            money(real_value)
        )

        st.caption(
            "VaR is a simplified parametric estimate, "
            "not a maximum possible loss."
        )

    st.markdown("### Portfolio allocation")

    display = allocation.copy()
    display["Weight"] = display["Weight"].map(
        lambda x: f"{x:.1f}%"
    )
    display["Amount"] = display["Amount"].map(money)

    st.dataframe(display, use_container_width=True, hide_index=True)

    st.markdown("### Wealth projection")

    years_list = list(range(horizon + 1))
    values = [
        capital * ((1 + metrics["return"]) ** y)
        for y in years_list
    ]

    projection_df = pd.DataFrame({
        "Year": years_list,
        "Projected Value": values
    })

    fig = px.line(
        projection_df,
        x="Year",
        y="Projected Value",
        markers=True,
        title="Illustrative portfolio growth"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Projection assumes a constant annual return. "
        "Actual market returns will vary."
    )


# =========================================================
# 2. ROBO-ADVISOR
# =========================================================

with tabs[1]:

    st.markdown("## Your explainable robo-advisor")

    st.write(
        "PortfolioGuard uses your risk assessment and investment "
        "horizon to suggest an illustrative portfolio strategy."
    )

    st.info(
        f"Your assessed profile is **{risk_profile}**. "
        f"The corresponding starting strategy is **{suggested_strategy}**."
    )

    chosen_strategy = st.selectbox(
        "Compare investment strategies",
        list(STRATEGIES.keys()),
        index=list(STRATEGIES.keys()).index(suggested_strategy)
    )

    weights = np.array(
        STRATEGIES[chosen_strategy], dtype=float
    ) / 100

    metrics = portfolio_metrics(weights, capital)

    a, b, c = st.columns(3)

    a.metric("Expected annual return",
             percentage(metrics["return"]))

    b.metric("Estimated volatility",
             percentage(metrics["volatility"]))

    c.metric("Sharpe ratio",
             f"{metrics['sharpe']:.2f}")

    strategy_df = ASSETS[["Asset", "Asset Class"]].copy()
    strategy_df["Allocation"] = weights * 100

    fig = px.bar(
        strategy_df,
        x="Asset",
        y="Allocation",
        color="Asset Class",
        title=f"{chosen_strategy} strategy"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Why this strategy?")

    if chosen_strategy == "Conservative":
        st.write(
            "This illustrative strategy has a larger allocation "
            "to lower-volatility asset classes. Its purpose is to "
            "demonstrate capital preservation and lower fluctuations, "
            "not guarantee protection against losses."
        )

    elif chosen_strategy == "Balanced":
        st.write(
            "This strategy combines growth-oriented assets with "
            "fixed-income and money-market exposure. It demonstrates "
            "a balance between potential growth and portfolio risk."
        )

    elif chosen_strategy == "Growth":
        st.write(
            "This strategy allocates more to equities and other "
            "growth-oriented assets. It may experience greater "
            "fluctuations and is used here to illustrate a longer-term "
            "growth approach."
        )

    else:
        st.write(
            "This educational allocation uses illustrative assets "
            "intended to represent a Shariah-conscious approach. "
            "Actual asset screening and compliance must be verified "
            "by qualified sources before investment."
        )

    st.markdown("### Strategy comparison")

    comparison = []

    for name, allocation in STRATEGIES.items():

        w = np.array(allocation) / 100
        m = portfolio_metrics(w, capital)

        comparison.append({
            "Strategy": name,
            "Expected Return": percentage(m["return"]),
            "Volatility": percentage(m["volatility"]),
            "Sharpe Ratio": round(m["sharpe"], 2),
            "Projected Value": money(
                future_value(capital, m["return"], horizon)
            )
        })

    st.dataframe(
        pd.DataFrame(comparison),
        use_container_width=True,
        hide_index=True
    )


# =========================================================
# 3. PORTFOLIO BUILDER
# =========================================================

with tabs[2]:

    st.markdown("## Build your own portfolio")

    st.write(
        "Choose an allocation strategy and customise the weight "
        "assigned to each sample asset."
    )

    starting_strategy = st.selectbox(
        "Starting template",
        ["Conservative", "Balanced", "Growth"]
    )

    defaults = STRATEGIES[starting_strategy]

    weights_input = []

    columns = st.columns(2)

    for i, row in ASSETS.iterrows():

        with columns[i % 2]:

            value = st.number_input(
                f"{row['Asset']} (%)",
                min_value=0,
                max_value=100,
                value=int(defaults[i]),
                step=1,
                key=f"builder_{i}"
            )

            weights_input.append(value)

    total_weight = sum(weights_input)

    st.metric("Total allocation", f"{total_weight}%")

    if total_weight != 100:

        st.warning(
            "Your portfolio allocation must equal 100% "
            "before calculations can be completed."
        )

    else:

        weights = np.array(weights_input) / 100

        metrics = portfolio_metrics(weights, capital)

        a, b, c = st.columns(3)

        a.metric(
            "Expected return",
            percentage(metrics["return"])
        )

        b.metric(
            "Portfolio volatility",
            percentage(metrics["volatility"])
        )

        c.metric(
            "Sharpe ratio",
            f"{metrics['sharpe']:.2f}"
        )

        portfolio_df = ASSETS[["Asset", "Asset Class"]].copy()
        portfolio_df["Weight"] = weights * 100
        portfolio_df["Investment"] = weights * capital

        st.dataframe(
            portfolio_df,
            use_container_width=True,
            hide_index=True
        )

        fig = px.pie(
            portfolio_df,
            values="Weight",
            names="Asset",
            hole=0.55,
            title="Your custom allocation"
        )

        st.plotly_chart(fig, use_container_width=True)

        csv = portfolio_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download portfolio allocation",
            csv,
            "portfolio_guard_allocation.csv",
            "text/csv"
        )


# =========================================================
# 4. WEALTH LAB
# =========================================================

with tabs[3]:

    st.markdown("## Wealth Intelligence Lab")

    strategy = st.selectbox(
        "Choose a portfolio for testing",
        list(STRATEGIES.keys()),
        key="lab_strategy"
    )

    weights = np.array(
        STRATEGIES[strategy], dtype=float
    ) / 100

    metrics = portfolio_metrics(weights, capital)

    st.markdown("### A. Market stress testing")

    scenarios = {
        "Equity market correction": [-0.30, 0.02, 0.01, 0.05, -0.10, -0.28, 0.00],
        "Severe market crash": [-0.45, 0.01, 0.01, 0.10, -0.20, -0.42, 0.00],
        "Inflation shock": [-0.12, -0.05, -0.03, 0.12, -0.08, -0.10, 0.00],
        "Interest rate shock": [-0.12, -0.08, -0.03, 0.00, -0.10, -0.11, 0.00],
        "Currency depreciation shock": [-0.05, 0.00, 0.00, 0.08, 0.00, -0.04, 0.00]
    }

    selected_scenario = st.selectbox(
        "Select market scenario",
        list(scenarios.keys())
    )

    shocks = np.array(scenarios[selected_scenario])

    scenario_return = np.dot(weights, shocks)
    scenario_loss = capital * scenario_return
    remaining = capital + scenario_loss

    a, b, c = st.columns(3)

    a.metric(
        "Estimated scenario impact",
        percentage(scenario_return)
    )

    b.metric(
        "Estimated change",
        money(scenario_loss)
    )

    c.metric(
        "Remaining portfolio value",
        money(remaining)
    )

    st.caption(
        "These are hypothetical shocks, not forecasts of market behaviour."
    )

    st.markdown("---")
    st.markdown("### B. Monte Carlo simulation")

    years = st.slider(
        "Simulation period",
        1, 20, 10,
        key="mc_years"
    )

    paths = monte_carlo(
        capital,
        metrics["return"],
        metrics["volatility"],
        years
    )

    median_path = np.percentile(paths, 50, axis=1)
    low_path = np.percentile(paths, 5, axis=1)
    high_path = np.percentile(paths, 95, axis=1)

    month = np.arange(years * 12 + 1)

    simulation_df = pd.DataFrame({
        "Month": month,
        "Median": median_path,
        "5th percentile": low_path,
        "95th percentile": high_path
    })

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=month,
        y=high_path,
        mode="lines",
        line=dict(width=0),
        showlegend=False
    ))

    fig.add_trace(go.Scatter(
        x=month,
        y=low_path,
        mode="lines",
        fill="tonexty",
        name="5th–95th percentile range"
    ))

    fig.add_trace(go.Scatter(
        x=month,
        y=median_path,
        mode="lines",
        name="Median simulated outcome"
    ))

    fig.update_layout(
        title="Monte Carlo portfolio outcomes",
        xaxis_title="Months",
        yaxis_title="Portfolio value (PKR)"
    )

    st.plotly_chart(fig, use_container_width=True)

    final_values = paths[-1]

    st.metric(
        "Median simulated final value",
        money(np.median(final_values))
    )

    st.metric(
        "5th percentile final value",
        money(np.percentile(final_values, 5))
    )

    st.metric(
        "95th percentile final value",
        money(np.percentile(final_values, 95))
    )

    st.caption(
        "This simulation uses simplified normally distributed "
        "monthly returns and assumed constant volatility. "
        "It does not model all real-world market behaviour."
    )

    st.markdown("---")
    st.markdown("### C. Risk analytics")

    a, b, c = st.columns(3)

    a.metric(
        "Annualised volatility",
        percentage(metrics["volatility"])
    )

    b.metric(
        "Sharpe ratio",
        f"{metrics['sharpe']:.2f}"
    )

    c.metric(
        "Parametric 95% VaR",
        money(metrics["var"])
    )

    st.write(
        "**Value at Risk:** The simplified 95% VaR estimates "
        "a one-year loss threshold under the model assumptions. "
        "It is not the maximum possible loss."
    )


# =========================================================
# 5. GOAL PLANNER
# =========================================================

with tabs[4]:

    st.markdown("## Goal-based wealth planner")

    st.write(
        "Turn a financial goal into a monthly investment plan."
    )

    goal_name = st.selectbox(
        "Select your financial goal",
        [
            "Higher education",
            "Emergency fund",
            "House down payment",
            "Retirement",
            "Personal wealth creation",
            "Custom goal"
        ]
    )

    goal_amount = st.number_input(
        "Target amount in today's money (PKR)",
        min_value=10000,
        max_value=100000000,
        value=1000000,
        step=50000
    )

    years = st.slider(
        "Years to achieve your goal",
        1, 30, 5,
        key="goal_years"
    )

    inflation = st.slider(
        "Assumed annual inflation (%)",
        0.0, 25.0, 8.0,
        step=0.5
    ) / 100

    return_assumption = st.slider(
        "Assumed annual investment return (%)",
        0.0, 30.0, 12.0,
        step=0.5
    ) / 100

    current_savings = st.number_input(
        "Current savings (PKR)",
        min_value=0,
        value=100000,
        step=10000
    )

    future_goal = goal_amount * ((1 + inflation) ** years)

    future_current_savings = future_value(
        current_savings,
        return_assumption,
        years
    )

    remaining_target = max(
        future_goal - future_current_savings, 0
    )

    monthly_needed = required_sip(
        remaining_target,
        return_assumption,
        years
    )

    a, b, c = st.columns(3)

    a.metric("Future target", money(future_goal))
    b.metric("Current savings future value",
             money(future_current_savings))
    c.metric("Required monthly investment",
             money(monthly_needed))

    st.markdown("### Test your monthly investment")

    monthly_investment = st.number_input(
        "Your planned monthly contribution (PKR)",
        min_value=0,
        value=int(monthly_needed),
        step=1000
    )

    projected_savings = (
        future_current_savings
        + sip_future_value(
            monthly_investment,
            return_assumption,
            years
        )
    )

    gap = projected_savings - future_goal

    if gap >= 0:
        st.success(
            f"You may exceed your goal by {money(gap)} "
            "under these assumptions."
        )
    else:
        st.warning(
            f"You may fall short of your goal by {money(abs(gap))}."
        )

    st.metric(
        "Projected total savings",
        money(projected_savings)
    )

    st.caption(
        "This calculator assumes regular end-of-month "
        "contributions and a constant annual return."
    )


# =========================================================
# 6. SMART REBALANCER
# =========================================================

with tabs[5]:

    st.markdown("## Smart portfolio rebalancer")

    st.write(
        "Enter your existing portfolio values and compare them "
        "with a target strategy."
    )

    target_strategy = st.selectbox(
        "Target allocation",
        list(STRATEGIES.keys()),
        key="rebalance_strategy"
    )

    target_weights = np.array(
        STRATEGIES[target_strategy], dtype=float
    ) / 100

    st.markdown("### Current portfolio values")

    current_values = []

    columns = st.columns(2)

    for i, asset in ASSETS.iterrows():

        with columns[i % 2]:

            value = st.number_input(
                asset["Asset"],
                min_value=0,
                max_value=100000000,
                value=int(capital * target_weights[i]),
                step=10000,
                key=f"current_{i}"
            )

            current_values.append(value)

    current_values = np.array(current_values, dtype=float)
    total_current = current_values.sum()

    if total_current <= 0:

        st.warning("Enter a positive portfolio value.")

    else:

        current_weights = current_values / total_current
        target_values = target_weights * total_current
        trade_values = target_values - current_values

        rebalance_df = pd.DataFrame({
            "Asset": ASSET_NAMES,
            "Current Value": current_values,
            "Current Weight (%)": current_weights * 100,
            "Target Weight (%)": target_weights * 100,
            "Target Value": target_values,
            "Required Change": trade_values
        })

        st.metric(
            "Current portfolio value",
            money(total_current)
        )

        st.dataframe(
            rebalance_df.style.format({
                "Current Value": "Rs. {:,.0f}",
                "Current Weight (%)": "{:.1f}%",
                "Target Weight (%)": "{:.1f}%",
                "Target Value": "Rs. {:,.0f}",
                "Required Change": "Rs. {:,.0f}"
            }),
            use_container_width=True
        )

        buys = trade_values[trade_values > 0].sum()
        sells = abs(trade_values[trade_values < 0].sum())

        a, b = st.columns(2)

        a.metric("Illustrative purchases", money(buys))
        b.metric("Illustrative sales", money(sells))

        st.caption(
            "The rebalancer estimates the changes needed to "
            "reach the target allocation. It does not execute trades "
            "or include actual brokerage charges or taxes."
        )


# =========================================================
# 7. WEALTH COACH
# =========================================================

with tabs[6]:

    st.markdown("## Your wealth behaviour coach")

    st.write(
        "Learn how common investing behaviours can affect "
        "long-term financial outcomes."
    )

    behaviour = st.selectbox(
        "Which situation describes you?",
        [
            "I want to invest everything in one popular stock.",
            "I panic when the market falls.",
            "I only look at expected returns.",
            "I ignore fees and inflation.",
            "I do not have a clear investment goal.",
            "I want to invest regularly."
        ]
    )

    advice = {
        "I want to invest everything in one popular stock.": (
            "Concentration risk",
            "A portfolio concentrated in one company or sector "
            "may be heavily affected by a single negative event. "
            "Explore diversification across asset classes and sectors."
        ),

        "I panic when the market falls.": (
            "Behavioural risk",
            "Market declines can trigger emotional decisions. "
            "Review your investment horizon and downside scenarios "
            "before making decisions."
        ),

        "I only look at expected returns.": (
            "Risk-return trade-off",
            "A higher expected return usually comes with higher "
            "uncertainty. Compare volatility, downside risk, "
            "and risk-adjusted returns."
        ),

        "I ignore fees and inflation.": (
            "Hidden wealth erosion",
            "Fees reduce investment growth, while inflation reduces "
            "purchasing power. Compare gross and net returns "
            "and examine real future value."
        ),

        "I do not have a clear investment goal.": (
            "Goal-setting gap",
            "Define an amount, time horizon, and purpose. "
            "A goal makes it easier to calculate required savings."
        ),

        "I want to invest regularly.": (
            "Systematic investing",
            "Regular contributions can build wealth over time. "
            "Use the SIP calculator to explore different contribution "
            "amounts and time horizons."
        )
    }

    heading, explanation = advice[behaviour]

    st.markdown(
        f"""
        <div class="panel">
            <h3>{heading}</h3>
            <p>{explanation}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("### Financial Health Score")

    strategy_weights = np.array(
        STRATEGIES[suggested_strategy], dtype=float
    ) / 100

    concentration = np.sum(strategy_weights ** 2)

    diversification_score = max(
        0, min(100, int((1 - concentration) * 130))
    )

    horizon_score = min(100, horizon * 5)

    risk_alignment_score = 85 if (
        (risk_profile == "Conservative"
         and suggested_strategy == "Conservative")
        or
        (risk_profile == "Moderate"
         and suggested_strategy == "Balanced")
        or
        (risk_profile == "Growth-oriented"
         and suggested_strategy == "Growth")
    ) else 60

    health_score = int(
        diversification_score * 0.40
        + horizon_score * 0.25
        + risk_alignment_score * 0.35
    )

    st.metric("Illustrative Financial Health Score",
              f"{health_score}/100")

    st.progress(health_score / 100)

    st.caption(
        "This educational score is not a credit score, "
        "investment rating, or professional suitability assessment."
    )


# =========================================================
# 8. BUSINESS MODEL SIMULATOR
# =========================================================

with tabs[7]:

    st.markdown("## PortfolioGuard business simulator")

    st.write(
        "Explore how a freemium wealth-tech business could "
        "generate revenue and cover its operating expenses."
    )

    subscribers = st.number_input(
        "Premium subscribers",
        min_value=0,
        value=1000,
        step=100
    )

    subscription_price = st.number_input(
        "Monthly subscription price (PKR)",
        min_value=0,
        value=300,
        step=50
    )

    hosting = st.number_input(
        "Cloud and hosting cost",
        min_value=0,
        value=40000,
        step=5000
    )

    development = st.number_input(
        "Development and maintenance",
        min_value=0,
        value=60000,
        step=5000
    )

    marketing = st.number_input(
        "Marketing cost",
        min_value=0,
        value=25000,
        step=5000
    )

    support = st.number_input(
        "Support and administration",
        min_value=0,
        value=35000,
        step=5000
    )

    revenue = subscribers * subscription_price

    expenses = (
        hosting + development + marketing + support
    )

    profit = revenue - expenses

    break_even = (
        np.ceil(expenses / subscription_price)
        if subscription_price > 0 else 0
    )

    a, b, c = st.columns(3)

    a.metric("Monthly revenue", money(revenue))
    b.metric("Monthly operating costs", money(expenses))
    c.metric("Monthly surplus / deficit", money(profit))

    st.metric(
        "Break-even subscriber count",
        f"{break_even:,.0f}"
    )

    business_df = pd.DataFrame({
        "Category": [
            "Subscription revenue",
            "Cloud and hosting",
            "Development",
            "Marketing",
            "Support"
        ],
        "Amount": [
            revenue,
            hosting,
            development,
            marketing,
            support
        ]
    })

    fig = px.bar(
        business_df,
        x="Category",
        y="Amount",
        title="Monthly business financial model"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "All figures are hypothetical classroom assumptions. "
        "Taxes, payment charges, licensing, and other expenses "
        "may increase actual costs."
    )


# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.markdown("""
<div style="text-align:center;color:#75877D;font-size:12px;">
    <b>PORTFOLIOGUARD PK | WEALTHOS</b><br>
    Invest with Insight. Manage Risk. Build Wealth Smarter.
    <br><br>
    Educational wealth-tech prototype.
    No live trading, custody, or regulated personalised investment advice.
    Sample asset returns, volatility, correlations, and projections
    are illustrative assumptions.
</div>
""", unsafe_allow_html=True)
