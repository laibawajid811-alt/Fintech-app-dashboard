
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

# -------------------------------------------------
# UniPay - Student Digital Wallet Prototype
# Educational demonstration only. No real payments.
# -------------------------------------------------

st.set_page_config(
    page_title="UniPay | Student Wallet",
    page_icon="💳",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --navy: #102a43;
    --blue: #2563eb;
    --muted: #64748b;
    --line: #e7edf5;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #f5f7fb;
    color: #172b4d;
}

[data-testid="stHeader"] {
    background: rgba(245,247,251,.92);
}

.block-container {
    max-width: 1440px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background: #102a43;
    border-right: 1px solid #1d3a56;
}

[data-testid="stSidebar"] > div:first-child {
    padding: 1.5rem 1rem;
}

[data-testid="stSidebar"] * {
    color: #eaf1fb;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #aebfd2;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: .45rem .6rem;
    border-radius: 9px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #1c3c5b;
}

.brand-lockup {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 3px;
}

.brand-mark {
    width: 38px;
    height: 38px;
    border-radius: 12px;
    background: #2563eb;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #fff;
    font-size: 20px;
    font-weight: 800;
}

.brand-name {
    color: #fff;
    font-size: 23px;
    font-weight: 800;
    letter-spacing: -.7px;
}

.sidebar-caption {
    color: #9fb3c8;
    font-size: 10px;
    letter-spacing: 1.5px;
    font-weight: 700;
    margin: 3px 0 22px 2px;
}

.topline {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 20px;
    margin-bottom: 22px;
}

.eyebrow {
    color: #64748b;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.2px;
    text-transform: uppercase;
}

.page-title {
    color: #102a43;
    font-size: 30px;
    font-weight: 800;
    letter-spacing: -1px;
    margin: 2px 0 4px;
}

.page-subtitle {
    color: #718096;
    font-size: 14px;
}

.profile-pill {
    display: flex;
    align-items: center;
    gap: 10px;
    background: #fff;
    border: 1px solid #e7edf5;
    border-radius: 14px;
    padding: 9px 14px;
    box-shadow: 0 3px 12px rgba(16,42,67,.04);
}

.avatar {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    background: #dbeafe;
    color: #1d4ed8;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 800;
}

.profile-name {
    color: #102a43;
    font-weight: 700;
    font-size: 13px;
}

.profile-id {
    color: #8291a5;
    font-size: 11px;
}

.wallet-card {
    background: linear-gradient(
        120deg,
        #102a43 0%,
        #174a7e 55%,
        #2563eb 100%
    );
    color: #fff;
    padding: 28px 30px;
    border-radius: 22px;
    min-height: 190px;
    box-shadow: 0 14px 30px rgba(37,99,235,.16);
    position: relative;
    overflow: hidden;
}

.wallet-card:after {
    content: '';
    position: absolute;
    width: 240px;
    height: 240px;
    border: 1px solid rgba(255,255,255,.12);
    border-radius: 50%;
    right: -65px;
    top: -110px;
    box-shadow:
        0 0 0 28px rgba(255,255,255,.035),
        0 0 0 58px rgba(255,255,255,.025);
}

.wallet-label {
    color: #c6d8ee;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
}

.wallet-amount {
    color: #fff;
    font-size: 34px;
    font-weight: 800;
    letter-spacing: -1px;
    margin: 12px 0 16px;
}

.wallet-meta {
    color: #d4e2f2;
    font-size: 12px;
}

.wallet-chip {
    display: inline-block;
    border: 1px solid rgba(255,255,255,.28);
    border-radius: 8px;
    padding: 5px 9px;
    color: #fff;
    font-size: 10px;
    letter-spacing: 1px;
    margin-top: 8px;
}

.section-heading {
    color: #102a43;
    font-size: 17px;
    font-weight: 800;
    margin: 12px 0 10px;
}

[data-testid="stMetric"] {
    background: #fff;
    border: 1px solid #e7edf5;
    border-radius: 16px;
    padding: 17px 18px;
    box-shadow: 0 4px 14px rgba(16,42,67,.035);
}

[data-testid="stMetricLabel"] {
    color: #718096 !important;
    font-size: 12px;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #102a43 !important;
    font-size: 22px;
    font-weight: 800;
}

[data-testid="stMetricDelta"] {
    font-size: 11px;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #fff;
    border: 1px solid #e7edf5;
    border-radius: 17px;
    padding: 18px;
    box-shadow: 0 4px 14px rgba(16,42,67,.035);
}

.stButton > button,
.stFormSubmitButton > button,
[data-testid="stDownloadButton"] button {
    background: #2563eb;
    color: #fff;
    border: 0;
    border-radius: 10px;
    padding: .55rem 1rem;
    font-weight: 700;
    min-height: 42px;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover,
[data-testid="stDownloadButton"] button:hover {
    background: #1d4ed8;
    color: #fff;
    border: 0;
}

.stTextInput input,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 10px;
}

[data-testid="stDataFrame"] {
    border: 1px solid #e7edf5;
    border-radius: 13px;
    overflow: hidden;
}

hr {
    border-color: #e7edf5;
}

.stAlert {
    border-radius: 12px;
}

footer {
    visibility: hidden;
}

@media (max-width: 800px) {
    .page-title {
        font-size: 24px;
    }

    .topline {
        align-items: flex-start;
        flex-direction: column;
    }

    .wallet-amount {
        font-size: 28px;
    }
}
</style>
""", unsafe_allow_html=True)


# ---------------- SAMPLE STUDENTS ----------------

STUDENTS = {
    "L1F23BBAM0052": {
        "name": "Laiba Wajid",
        "program": "BS Business Administration",
        "balance": 12500.0
    },

    "L1F23BBAM0055": {
        "name": "Rana Zohab Ahmed",
        "program": "BS Computer Science",
        "balance": 8400.0
    },

    "L1F23BBAM0087": {
        "name": "Fatima Ali Khan",
        "program": "BS Psychology",
        "balance": 6200.0
    },

    "L1F23BBAM0064": {
        "name": "Qasim Abbas Bharwana",
        "program": "BS Accounting & Finance",
        "balance": 15750.0
    }
}


MERCHANTS = {
    "Campus Cafeteria": "Food",
    "UCP Bookstore": "Books & Stationery",
    "Printing & Photocopy Shop": "Printing",
    "Campus Coffee Shop": "Food",
    "University Transport": "Transport"
}


# ---------------- INITIAL TRANSACTIONS ----------------

def initial_transactions():

    data = [
        ("TXN1001", "Campus Cafeteria", "Food", -450,
         "Payment", "Completed", "L1F23BBAM0052", "2026-12-02"),

        ("TXN1002", "Wallet Top-up", "Top-up", 5000,
         "Add Money", "Completed", "L1F23BBAM0052", "2026-12-03"),

        ("TXN1003", "UCP Bookstore", "Books & Stationery", -850,
         "Payment", "Completed", "L1F23BBAM0052", "2026-12-05"),

        ("TXN1004", "Transfer to Rana Zohab Ahmed", "Transfer", -700,
         "Transfer", "Completed", "L1F23BBAM0052", "2026-12-07"),

        ("TXN1005", "Printing Shop", "Printing", -250,
         "Payment", "Completed", "L1F23BBAM0052", "2026-12-09"),

        ("TXN1006", "Family Transfer", "Received", 3000,
         "Received", "Completed", "L1F23BBAM0052", "2026-12-11"),

        ("TXN1007", "Campus Coffee Shop", "Food", -320,
         "Payment", "Completed", "L1F23BBAM0052", "2026-12-13"),

        ("TXN1008", "University Fee", "Education", -2000,
         "Fee Payment", "Completed", "L1F23BBAM0052", "2026-12-15")
    ]

    return pd.DataFrame(data, columns=[
        "Transaction ID",
        "Description",
        "Category",
        "Amount",
        "Type",
        "Status",
        "Student ID",
        "Date"
    ])


# ---------------- SESSION STATE ----------------

if "balances" not in st.session_state:

    st.session_state.balances = {
        sid: info["balance"]
        for sid, info in STUDENTS.items()
    }

else:

    for sid, info in STUDENTS.items():
        st.session_state.balances.setdefault(
            sid, info["balance"]
        )

    st.session_state.balances = {
        sid: st.session_state.balances[sid]
        for sid in STUDENTS
    }


if "transactions" not in st.session_state:

    st.session_state.transactions = initial_transactions()

else:

    txns = st.session_state.transactions.copy()

    if "Student ID" in txns.columns:
        txns = txns[
            txns["Student ID"].isin(STUDENTS.keys())
        ]

    st.session_state.transactions = txns


if "active_student" not in st.session_state:
    st.session_state.active_student = "L1F23BBAM0052"

if st.session_state.active_student not in STUDENTS:
    st.session_state.active_student = "L1F23BBAM0052"


if "txn_counter" not in st.session_state:
    st.session_state.txn_counter = 2001


if "budgets" not in st.session_state:

    st.session_state.budgets = {
        "Food": 5000,
        "Books & Stationery": 3000,
        "Printing": 1500,
        "Transport": 2500,
        "Education": 10000,
        "Other": 2000
    }


# ---------------- HELPER FUNCTIONS ----------------

def money(value):
    return f"PKR {value:,.2f}"


def add_transaction(
    description,
    category,
    amount,
    txn_type,
    student_id=None
):

    sid = student_id or st.session_state.active_student

    txn_id = f"UP{st.session_state.txn_counter}"
    st.session_state.txn_counter += 1

    new_row = pd.DataFrame([{
        "Transaction ID": txn_id,
        "Description": description,
        "Category": category,
        "Amount": float(amount),
        "Type": txn_type,
        "Status": "Completed",
        "Student ID": sid,
        "Date": date.today().isoformat()
    }])

    st.session_state.transactions = pd.concat(
        [new_row, st.session_state.transactions],
        ignore_index=True
    )


# ---------------- ACTIVE STUDENT ----------------

active_id = st.session_state.active_student

student = STUDENTS[active_id]

balance = st.session_state.balances[active_id]

student_txns = st.session_state.transactions[
    st.session_state.transactions["Student ID"] == active_id
].copy()

student_txns["Date"] = pd.to_datetime(
    student_txns["Date"],
    errors="coerce"
)


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown(
        '<div class="brand-lockup">'
        '<div class="brand-mark">U</div>'
        '<div class="brand-name">UniPay</div>'
        '</div>'
        '<div class="sidebar-caption">'
        'SMART PAYMENTS FOR STUDENT LIFE'
        '</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("**ACCOUNT PROFILE**")

    student_ids = list(STUDENTS.keys())

    if st.session_state.get("student_selector") not in student_ids:
        st.session_state.pop("student_selector", None)

    selected_id = st.selectbox(
        "Select student",
        student_ids,
        format_func=lambda x: (
            f"{STUDENTS[x]['name']} ({x})"
        ),
        index=student_ids.index(active_id),
        key="student_selector"
    )

    if selected_id != active_id:
        st.session_state.active_student = selected_id
        st.rerun()

    st.caption(student["program"])

    page = st.radio(
        "NAVIGATION",
        [
            "Dashboard",
            "My Wallet",
            "Send Money",
            "Campus Payments",
            "University Fees",
            "Transactions",
            "Analytics",
            "Revenue Simulation"
        ]
    )

    st.divider()
    st.caption("UNIVERSITY OF CENTRAL PUNJAB")
    st.caption("Demo environment · Simulated funds")


# ---------------- PAGE HEADER ----------------

page_descriptions = {

    "Dashboard": (
        "OVERVIEW",
        "Your campus money, at a glance."
    ),

    "My Wallet": (
        "WALLET",
        "Manage your balance and add funds."
    ),

    "Send Money": (
        "TRANSFERS",
        "Send money to another UniPay student."
    ),

    "Campus Payments": (
        "CAMPUS",
        "Pay participating campus merchants."
    ),

    "University Fees": (
        "UNIVERSITY",
        "Manage your university fee payments."
    ),

    "Transactions": (
        "ACTIVITY",
        "Review and search your payment history."
    ),

    "Analytics": (
        "INSIGHTS",
        "Understand your spending and budgets."
    ),

    "Revenue Simulation": (
        "BUSINESS MODEL",
        "Explore UniPay's potential revenue."
    )
}


page_kicker, page_description = page_descriptions[page]

initials = "".join(
    part[0] for part in student["name"].split()[:2]
).upper()


st.markdown(
    f"""
    <div class="topline">

        <div>
            <div class="eyebrow">{page_kicker}</div>

            <div class="page-title">{page}</div>

            <div class="page-subtitle">
                {page_description}
            </div>
        </div>

        <div class="profile-pill">

            <div class="avatar">{initials}</div>

            <div>
                <div class="profile-name">
                    {student['name']}
                </div>

                <div class="profile-id">
                    {active_id}
                </div>
            </div>

        </div>

    </div>
    """,
    unsafe_allow_html=True
)


# =================================================
# 1. DASHBOARD
# =================================================

if page == "Dashboard":

    st.markdown(
        f"### Good to see you, {student['name'].split()[0]} 👋"
    )

    st.markdown(
        "<div class='page-subtitle'>"
        "Here's what's happening with your UniPay account today."
        "</div>",
        unsafe_allow_html=True
    )

    st.write("")

    total_spent = abs(
        student_txns.loc[
            student_txns["Amount"] < 0,
            "Amount"
        ].sum()
    )

    total_received = student_txns.loc[
        student_txns["Amount"] > 0,
        "Amount"
    ].sum()

    m1, m2, m3 = st.columns(3)

    m1.metric(
        "Available balance",
        money(balance)
    )

    m2.metric(
        "Total spending",
        money(total_spent)
    )

    m3.metric(
        "Total transactions",
        len(student_txns)
    )

    st.write("")

    st.markdown(
        f"""
        <div class="wallet-card">

            <div class="wallet-label">
                AVAILABLE WALLET BALANCE
            </div>

            <div class="wallet-amount">
                {money(balance)}
            </div>

            <div class="wallet-meta">
                {student['name']} &nbsp; · &nbsp;
                {student['program']}
            </div>

            <div class="wallet-chip">
                UNIPAY STUDENT WALLET
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    left, right = st.columns(
        [1.45, 1],
        gap="large"
    )

    with left:

        st.markdown(
            '<div class="section-heading">Recent activity</div>',
            unsafe_allow_html=True
        )

        if student_txns.empty:

            st.info("No transactions yet.")

        else:

            recent = student_txns[
                [
                    "Date",
                    "Description",
                    "Type",
                    "Amount",
                    "Status"
                ]
            ].head(6).copy()

            recent["Amount"] = recent["Amount"].apply(
                lambda x:
                f"+ {money(x)}"
                if x > 0
                else f"− {money(abs(x))}"
            )

            st.dataframe(
                recent,
                use_container_width=True,
                hide_index=True
            )

    with right:

        st.markdown(
            '<div class="section-heading">Spending breakdown</div>',
            unsafe_allow_html=True
        )

        spending = student_txns[
            student_txns["Amount"] < 0
        ].copy()

        if spending.empty:

            st.info(
                "Your spending chart will appear here "
                "after your first payment."
            )

        else:

            spending["Spent"] = spending["Amount"].abs()

            chart = spending.groupby(
                "Category",
                as_index=False
            )["Spent"].sum()

            fig = px.pie(
                chart,
                names="Category",
                values="Spent",
                hole=0.68,
                color_discrete_sequence=[
                    "#2563eb",
                    "#60a5fa",
                    "#93c5fd",
                    "#1e40af",
                    "#bfdbfe"
                ]
            )

            fig.update_layout(
                margin=dict(t=8, b=8, l=8, r=8),
                showlegend=True,
                legend=dict(
                    orientation="h",
                    y=-0.12
                ),
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)"
            )

            st.plotly_chart(
                fig,
                use_container_width=True,
                config={"displayModeBar": False}
            )


# =================================================
# 2. MY WALLET
# =================================================

elif page == "My Wallet":

    st.markdown(
        '<div class="wallet-card">'
        '<div class="wallet-label">CURRENT WALLET BALANCE</div>'
        f'<div class="wallet-amount">{money(balance)}</div>'
        f'<div class="wallet-meta">{student["name"]} · {active_id}</div>'
        '</div>',
        unsafe_allow_html=True
    )

    st.write("")

    st.markdown(
        '<div class="section-heading">'
        'Add money to your wallet'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown("### Add Money")

    st.write(
        "Simulate adding funds to your UniPay wallet."
    )

    with st.form("topup_form"):

        amount = st.number_input(
            "Top-up Amount (PKR)",
            min_value=100.0,
            max_value=100000.0,
            value=1000.0,
            step=100.0
        )

        source = st.selectbox(
            "Funding Source",
            [
                "Bank Transfer (Simulated)",
                "Family Transfer (Simulated)"
            ]
        )

        submitted = st.form_submit_button("Add Funds")

    if submitted:

        if amount <= 0:

            st.error(
                "Enter an amount greater than zero."
            )

        else:

            st.session_state.balances[active_id] += amount

            add_transaction(
                f"Wallet Top-up - {source}",
                "Top-up",
                amount,
                "Add Money"
            )

            st.success(
                f"{money(amount)} added successfully (simulation)."
            )

            st.rerun()

    st.info(
        "This prototype changes only simulated balances "
        "during your current app session."
    )


# =================================================
# 3. SEND MONEY
# =================================================

elif page == "Send Money":

    st.markdown(
        "<div class='section-heading'>"
        "Make a student-to-student transfer"
        "</div>",
        unsafe_allow_html=True
    )

    st.write(
        "Transfer simulated funds to another UniPay student."
    )

    recipients = [
        sid for sid in STUDENTS
        if sid != active_id
    ]

    with st.form("transfer_form"):

        recipient_id = st.selectbox(
            "Recipient",
            recipients,
            format_func=lambda x:
            f"{STUDENTS[x]['name']} ({x})"
        )

        amount = st.number_input(
            "Transfer Amount (PKR)",
            min_value=100.0,
            max_value=100000.0,
            value=500.0,
            step=100.0
        )

        note = st.text_input(
            "Payment Note (Optional)",
            placeholder="e.g. Lunch contribution"
        )

        submitted = st.form_submit_button(
            "Confirm Transfer"
        )

    if submitted:

        if amount <= 0:

            st.error("Enter a valid amount.")

        elif amount > st.session_state.balances[active_id]:

            st.error("Insufficient wallet balance.")

        else:

            st.session_state.balances[active_id] -= amount

            st.session_state.balances[recipient_id] += amount

            description = (
                f"Transfer to {STUDENTS[recipient_id]['name']}"
            )

            if note.strip():
                description += f" - {note.strip()}"

            add_transaction(
                description,
                "Transfer",
                -amount,
                "Transfer",
                student_id=active_id
            )

            add_transaction(
                f"Transfer received from {student['name']}",
                "Received",
                amount,
                "Received",
                student_id=recipient_id
            )

            st.success(
                f"Transfer of {money(amount)} completed (simulation)."
            )

            st.rerun()

    st.metric(
        "Your Current Balance",
        money(balance)
    )


# =================================================
# 4. CAMPUS PAYMENTS
# =================================================

elif page == "Campus Payments":

    st.markdown(
        "<div class='section-heading'>Pay at campus</div>",
        unsafe_allow_html=True
    )

    st.write(
        "Make a simulated payment to a participating "
        "UCP campus merchant."
    )

    with st.form("campus_payment_form"):

        merchant = st.selectbox(
            "Select Merchant",
            list(MERCHANTS.keys())
        )

        st.markdown(
            "**Merchant Payment Method: QR Code**"
        )

        st.image(
            "https://api.qrserver.com/v1/create-qr-code/"
            "?size=150x150&data=UNIPAY-UCP-DEMO-MERCHANT",
            width=150,
            caption=(
                "Demo QR Code - Not connected to a payment network"
            )
        )

        amount = st.number_input(
            "Payment Amount (PKR)",
            min_value=10.0,
            max_value=50000.0,
            value=250.0,
            step=10.0
        )

        submitted = st.form_submit_button(
            "Pay Merchant"
        )

    if submitted:

        if amount <= 0:

            st.error("Enter a valid payment amount.")

        elif amount > st.session_state.balances[active_id]:

            st.error("Insufficient wallet balance.")

        else:

            st.session_state.balances[active_id] -= amount

            category = MERCHANTS[merchant]

            add_transaction(
                merchant,
                category,
                -amount,
                "Campus Payment"
            )

            st.success(
                f"Payment of {money(amount)} to {merchant} "
                "completed (simulation)."
            )

            st.rerun()

    st.caption(
        "Real merchant QR payments would require an "
        "authorized payment partner."
    )


# =================================================
# 5. UNIVERSITY FEES
# =================================================

elif page == "University Fees":

    st.markdown(
        "<div class='section-heading'>"
        "Pay university charges"
        "</div>",
        unsafe_allow_html=True
    )

    st.write(
        "Simulate payment of selected university charges."
    )

    with st.form("fee_form"):

        fee_type = st.selectbox(
            "Fee Category",
            [
                "Tuition Installment",
                "Examination Fee",
                "Library Charges",
                "Student Card Replacement",
                "Other University Charge"
            ]
        )

        fee_amount = st.number_input(
            "Amount (PKR)",
            min_value=100.0,
            max_value=500000.0,
            value=5000.0,
            step=500.0
        )

        reference = st.text_input(
            "Fee Voucher / Reference Number",
            placeholder="e.g. UCP-FEE-001"
        )

        submitted = st.form_submit_button(
            "Pay University Fee"
        )

    if submitted:

        if not reference.strip():

            st.error(
                "Enter a fee voucher or reference number."
            )

        elif fee_amount > st.session_state.balances[active_id]:

            st.error("Insufficient wallet balance.")

        else:

            st.session_state.balances[active_id] -= fee_amount

            add_transaction(
                f"{fee_type} ({reference.strip()})",
                "Education",
                -fee_amount,
                "Fee Payment"
            )

            st.success(
                f"{fee_type} payment of {money(fee_amount)} "
                "recorded (simulation)."
            )

            st.rerun()


# =================================================
# 6. TRANSACTIONS
# =================================================

elif page == "Transactions":

    st.markdown(
        "<div class='section-heading'>"
        "Your transaction history"
        "</div>",
        unsafe_allow_html=True
    )

    if student_txns.empty:

        st.info("No transactions found.")

    else:

        f1, f2 = st.columns(2)

        types = ["All"] + sorted(
            student_txns["Type"].dropna().unique().tolist()
        )

        selected_type = f1.selectbox(
            "Filter by Transaction Type",
            types
        )

        search = f2.text_input(
            "Search Description"
        )

        filtered = student_txns.copy()

        if selected_type != "All":

            filtered = filtered[
                filtered["Type"] == selected_type
            ]

        if search:

            filtered = filtered[
                filtered["Description"].str.contains(
                    search,
                    case=False,
                    na=False
                )
            ]

        st.dataframe(
            filtered[
                [
                    "Transaction ID",
                    "Date",
                    "Description",
                    "Category",
                    "Amount",
                    "Type",
                    "Status"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

        csv = filtered.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "Download Transaction History (CSV)",
            csv,
            file_name="unipay_transactions.csv",
            mime="text/csv"
        )


# =================================================
# 7. ANALYTICS
# =================================================

elif page == "Analytics":

    st.markdown(
        "<div class='section-heading'>"
        "Your spending insights"
        "</div>",
        unsafe_allow_html=True
    )

    spending = student_txns[
        student_txns["Amount"] < 0
    ].copy()

    if spending.empty:

        st.info(
            "Make a simulated payment to generate spending analytics."
        )

    else:

        spending["Spent"] = spending["Amount"].abs()

        category_data = spending.groupby(
            "Category",
            as_index=False
        )["Spent"].sum()

        a, b = st.columns(2)

        with a:

            st.markdown("### Spending by Category")

            fig = px.bar(
                category_data,
                x="Category",
                y="Spent",
                text_auto=".2s",
                color="Category"
            )

            fig.update_layout(
                showlegend=False,
                yaxis_title="Amount (PKR)",
                xaxis_title="",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with b:

            st.markdown("### Monthly Budget Tracker")

            for category, budget in st.session_state.budgets.items():

                spent = float(
                    category_data.loc[
                        category_data["Category"] == category,
                        "Spent"
                    ].sum()
                )

                st.write(
                    f"**{category}** - "
                    f"{money(spent)} / {money(budget)}"
                )

                st.progress(
                    min(spent / budget, 1.0)
                    if budget else 0.0
                )

                if spent > budget:

                    st.warning(
                        f"You have exceeded your "
                        f"{category.lower()} budget."
                    )

        st.markdown("### Set Your Monthly Budgets")

        with st.form("budget_form"):

            new_budgets = {}

            cols = st.columns(3)

            for i, category in enumerate(
                st.session_state.budgets
            ):

                with cols[i % 3]:

                    new_budgets[category] = st.number_input(
                        f"{category} Budget (PKR)",
                        min_value=0,
                        max_value=500000,
                        value=int(
                            st.session_state.budgets[category]
                        ),
                        step=500,
                        key=f"budget_{category}"
                    )

            saved = st.form_submit_button(
                "Save Budgets"
            )

        if saved:

            st.session_state.budgets.update(new_budgets)

            st.success("Budgets updated.")

            st.rerun()


# =================================================
# 8. REVENUE SIMULATION
# =================================================

elif page == "Revenue Simulation":

    st.markdown(
        "<div class='section-heading'>"
        "Explore the UniPay business model"
        "</div>",
        unsafe_allow_html=True
    )

    st.write(
        "Explore how UniPay could earn revenue through "
        "campus merchant transactions and university service fees."
    )

    st.caption(
        "All values are hypothetical academic assumptions."
    )

    c1, c2 = st.columns(2)

    with c1:

        active_students = st.number_input(
            "Active Students",
            min_value=100,
            max_value=50000,
            value=2000,
            step=100
        )

        transactions_per_student = st.number_input(
            "Transactions per Student / Month",
            min_value=1,
            max_value=100,
            value=20
        )

        average_amount = st.number_input(
            "Average Transaction Amount (PKR)",
            min_value=10,
            max_value=100000,
            value=300,
            step=50
        )

    with c2:

        commission_rate = st.slider(
            "Merchant Commission Rate (%)",
            0.0,
            3.0,
            0.5,
            0.1
        )

        university_fee = st.number_input(
            "Monthly University Service Fee (PKR)",
            min_value=0,
            max_value=1000000,
            value=30000,
            step=5000
        )

        operating_cost = st.number_input(
            "Estimated Monthly Operating Costs (PKR)",
            min_value=0,
            max_value=1000000,
            value=55000,
            step=5000
        )

    volume = (
        active_students
        * transactions_per_student
        * average_amount
    )

    commission_revenue = (
        volume * commission_rate / 100
    )

    total_revenue = (
        commission_revenue + university_fee
    )

    operating_result = (
        total_revenue - operating_cost
    )

    st.divider()

    r1, r2, r3, r4 = st.columns(4)

    r1.metric(
        "Monthly Payment Volume",
        money(volume)
    )

    r2.metric(
        "Commission Revenue",
        money(commission_revenue)
    )

    r3.metric(
        "Total Monthly Revenue",
        money(total_revenue)
    )

    r4.metric(
        "Operating Result",
        money(operating_result),
        delta=(
            "Surplus"
            if operating_result >= 0
            else "Deficit"
        )
    )

    revenue_df = pd.DataFrame({
        "Revenue Stream": [
            "Merchant Commission",
            "University Service Fee"
        ],

        "Amount (PKR)": [
            commission_revenue,
            university_fee
        ]
    })

    fig = px.bar(
        revenue_df,
        x="Revenue Stream",
        y="Amount (PKR)",
        text_auto=".2s",
        color="Revenue Stream"
    )

    fig.update_layout(
        showlegend=False,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.info(
        "The simulation excludes taxes and payment-partner "
        "charges not included in the operating-cost assumption."
    )


# ---------------- DISCLAIMER ----------------

st.divider()

st.caption(
    "Disclaimer: UniPay is an educational prototype using demo "
    "student accounts and simulated balances. It is not a bank, "
    "does not store real money, does not process actual payments "
    "and does not provide financial advice. A real service would "
    "require university agreements and an appropriately authorized "
    "financial partner."
)
