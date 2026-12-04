
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="BlueVest | Investment Robo Advisor",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# CUSTOM BLUE THEME
# --------------------------------------------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(
        135deg,
        #061b3a 0%,
        #0b3b70 48%,
        #087ca7 100%
    );
    color: white;
}

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #06152e,
        #0a2e55
    );
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stMetric"] {
    background: rgba(255,255,255,0.09);
    border: 1px solid rgba(255,255,255,0.16);
    padding: 15px;
    border-radius: 14px;
}

.hero {
    padding: 26px 28px;
    border-radius: 20px;
    background: linear-gradient(
        110deg,
        rgba(4,20,48,.88),
        rgba(0,126,167,.45)
    );
    border: 1px solid rgba(255,255,255,.18);
    margin-bottom: 22px;
}

.hero h1 {
    color: white;
    font-size: 2.5rem;
    margin: 0;
}

.hero p {
    color: #d6eaff;
    font-size: 1.05rem;
}

.stButton > button {
    background: #18b8d5;
    color: #06223e;
    border: none;
    border-radius: 10px;
    font-weight: bold;
}

.stButton > button:hover {
    background: #75e2f2;
    color: #06223e;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# INVESTMENT RISK PROFILES
# --------------------------------------------------

RISK_PROFILES = {

    "Conservative": {
        "description": "Prioritizes capital stability and lower volatility.",
        "allocation": {
            "Cash & Equivalents": 10,
            "Bonds": 55,
            "Equities": 30,
            "Real Assets": 5
        },
        "return": 0.045,
        "volatility": 0.055
    },

    "Moderate": {
        "description": "Balances long-term growth with defensive investments.",
        "allocation": {
            "Cash & Equivalents": 5,
            "Bonds": 35,
            "Equities": 50,
            "Real Assets": 10
        },
        "return": 0.065,
        "volatility": 0.095
    },

    "Growth": {
        "description": "Focuses on long-term capital appreciation.",
        "allocation": {
            "Cash & Equivalents": 3,
            "Bonds": 17,
            "Equities": 70,
            "Real Assets": 10
        },
        "return": 0.080,
        "volatility": 0.135
    },

    "Aggressive": {
        "description": "Prioritizes growth while accepting substantial risk.",
        "allocation": {
            "Cash & Equivalents": 2,
            "Bonds": 8,
            "Equities": 80,
            "Real Assets": 10
        },
        "return": 0.092,
        "volatility": 0.175
    }
}


# --------------------------------------------------
# RISK ASSESSMENT FUNCTION
# --------------------------------------------------

def choose_profile(horizon, loss_tolerance, experience):

    score = 0

    score += (
        0 if horizon == "Under 3 years"
        else 1 if horizon == "3–7 years"
        else 2
    )

    score += {
        "Very low": 0,
        "Some": 1,
        "High": 2
    }[loss_tolerance]

    score += {
        "Beginner": 0,
        "Some experience": 1,
        "Experienced": 2
    }[experience]

    if score <= 1:
        return "Conservative"

    elif score <= 3:
        return "Moderate"

    elif score <= 5:
        return "Growth"

    return "Aggressive"


# --------------------------------------------------
# FUTURE VALUE CALCULATION
# --------------------------------------------------

def future_value(initial, monthly, annual_return, years):

    months = int(years * 12)

    monthly_rate = (
        (1 + annual_return) ** (1 / 12)
    ) - 1

    balance = initial

    values = [balance]

    for _ in range(months):

        balance = (
            balance * (1 + monthly_rate)
            + monthly
        )

        values.append(balance)

    return np.array(values)


# --------------------------------------------------
# APPLICATION HEADER
# --------------------------------------------------

st.markdown("""
<div class="hero">

    <h1>BlueVest 📈</h1>

    <p>
    Your Smart Investment Robo-Advisor
    </p>

</div>
""", unsafe_allow_html=True)


st.warning(
    "Educational prototype only. This application "
    "does not provide regulated financial advice, "
    "execute trades, or guarantee investment returns."
)


# --------------------------------------------------
# SIDEBAR: USER INFORMATION
# --------------------------------------------------

with st.sidebar:

    st.title("Investor Profile")

    st.caption(
        "Provide your information to generate "
        "an illustrative investment profile."
    )

    age = st.slider(
        "Your Age",
        18,
        90,
        30
    )

    horizon = st.selectbox(
        "Investment Time Horizon",
        [
            "Under 3 years",
            "3–7 years",
            "More than 7 years"
        ]
    )

    loss_tolerance = st.select_slider(
        "Risk Tolerance",
        options=[
            "Very low",
            "Some",
            "High"
        ],
        value="Some"
    )

    experience = st.selectbox(
        "Investment Experience",
        [
            "Beginner",
            "Some experience",
            "Experienced"
        ]
    )

    currency = st.selectbox(
        "Currency",
        ["PKR", "USD", "GBP", "EUR"]
    )

    st.divider()

    st.caption(
        "BlueVest Investment Planning Platform"
    )


# --------------------------------------------------
# GENERATE INVESTMENT PROFILE
# --------------------------------------------------

profile_name = choose_profile(
    horizon,
    loss_tolerance,
    experience
)

profile = RISK_PROFILES[profile_name]


st.subheader("Your Investment Profile")

col1, col2 = st.columns([1, 2])

with col1:

    st.metric(
        "Recommended Risk Profile",
        profile_name
    )

with col2:

    st.write(profile["description"])

    st.caption(
        f"Your selected investment horizon is {horizon}. "
        f"Your age is {age}."
    )


# --------------------------------------------------
# ASSET ALLOCATION
# --------------------------------------------------

st.divider()

st.subheader("Recommended Asset Allocation")

allocation_df = pd.DataFrame({

    "Asset Class": list(
        profile["allocation"].keys()
    ),

    "Allocation (%)": list(
        profile["allocation"].values()
    )

})


col_chart, col_table = st.columns([1.4, 1])

with col_chart:

    fig = px.pie(
        allocation_df,
        names="Asset Class",
        values="Allocation (%)",
        hole=0.58,
        title=f"{profile_name} Portfolio Allocation",
        template="plotly_dark"
    )

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


with col_table:

    st.dataframe(
        allocation_df,
        use_container_width=True,
        hide_index=True
    )

    st.info(
        "These are illustrative asset-class "
        "allocations, not specific security recommendations."
    )


# --------------------------------------------------
# INVESTMENT CALCULATOR
# --------------------------------------------------

st.divider()

st.subheader("Investment Growth Calculator")

st.write(
    "Calculate the potential future value of your "
    "investments based on your selected inputs."
)


col1, col2, col3 = st.columns(3)

with col1:

    initial_investment = st.number_input(
        f"Initial Investment ({currency})",
        min_value=0.0,
        value=100000.0,
        step=10000.0
    )

with col2:

    monthly_contribution = st.number_input(
        f"Monthly Investment ({currency})",
        min_value=0.0,
        value=10000.0,
        step=1000.0
    )

with col3:

    years = st.slider(
        "Investment Duration (Years)",
        1,
        40,
        15
    )


assumed_return = st.slider(
    "Expected Annual Return (%)",
    -5.0,
    15.0,
    float(profile["return"] * 100),
    0.5
) / 100


# --------------------------------------------------
# CALCULATE PORTFOLIO VALUE
# --------------------------------------------------

values = future_value(
    initial_investment,
    monthly_contribution,
    assumed_return,
    years
)


months = np.arange(len(values))

projection = pd.DataFrame({

    "Month": months,

    "Year": months / 12,

    "Portfolio Value": values

})


total_contributed = (
    initial_investment
    + monthly_contribution * years * 12
)

estimated_value = values[-1]

estimated_growth = (
    estimated_value - total_contributed
)


# --------------------------------------------------
# FINANCIAL DASHBOARD
# --------------------------------------------------

st.subheader("Investment Dashboard")

m1, m2, m3 = st.columns(3)

m1.metric(
    "Projected Portfolio Value",
    f"{currency} {estimated_value:,.0f}"
)

m2.metric(
    "Total Investment",
    f"{currency} {total_contributed:,.0f}"
)

m3.metric(
    "Estimated Gain / Loss",
    f"{currency} {estimated_growth:,.0f}"
)


# --------------------------------------------------
# PORTFOLIO GROWTH CHART
# --------------------------------------------------

st.subheader("Portfolio Growth Projection")

growth_fig = go.Figure()

growth_fig.add_trace(

    go.Scatter(

        x=projection["Year"],

        y=projection["Portfolio Value"],

        mode="lines",

        name="Projected Portfolio Value",

        line=dict(width=3),

        fill="tozeroy"

    )

)


growth_fig.add_hline(

    y=total_contributed,

    line_dash="dash",

    annotation_text="Total Contributions"

)


growth_fig.update_layout(

    title="Hypothetical Investment Growth",

    xaxis_title="Investment Period (Years)",

    yaxis_title=f"Portfolio Value ({currency})",

    paper_bgcolor="rgba(0,0,0,0)",

    plot_bgcolor="rgba(0,0,0,0)",

    font_color="white"

)


st.plotly_chart(
    growth_fig,
    use_container_width=True
)


st.caption(
    "Projections assume a constant annual return converted "
    "to a monthly rate and contributions at month-end. "
    "Fees, taxes, inflation, and market fluctuations are excluded."
)


# --------------------------------------------------
# RISK PROFILE INFORMATION
# --------------------------------------------------

with st.expander("Understand Your Risk Profile"):

    st.write(
        "BlueVest uses a simple questionnaire to "
        "assign an illustrative investment profile."
    )

    st.write(
        "A real suitability assessment should also "
        "consider income, debt, emergency savings, "
        "liquidity needs, investment knowledge, and "
        "capacity for loss."
    )

    st.write(
        f"Illustrative annual volatility assumption: "
        f"{profile['volatility'] * 100:.1f}%"
    )


# --------------------------------------------------
# DISCLAIMER
# --------------------------------------------------

with st.expander("Financial Disclaimer"):

    st.markdown("""
    - This application is an educational prototype.
    - It does not provide regulated financial advice.
    - It does not connect to brokerage accounts.
    - It does not execute investment transactions.
    - Historical or hypothetical returns do not guarantee future performance.
    - Actual investment outcomes may differ significantly.
    - Consult an appropriately licensed financial professional before making investment decisions.
    """)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.markdown(
    """
    <center>
        <p style="color:#d6eaff;">
            BlueVest | Smart Investment Planning
            <br>
            Built with Python and Streamlit
        </p>
    </center>
    """,
    unsafe_allow_html=True
)

