
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

# ============================================================
# UNIPAY - STUDENT DIGITAL WALLET
# SadaPay-inspired visual design | Educational prototype
# ============================================================

st.set_page_config(
    page_title="UniPay | Student Wallet",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# DESIGN SYSTEM
# ============================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --yellow: #F7E600;
    --black: #171717;
    --grey: #777777;
    --background: #F7F7F5;
    --white: #FFFFFF;
    --border: #EAEAE6;
    --green: #16864B;
    --red: #D94B4B;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: var(--background);
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1350px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] > div:first-child {
    padding: 25px 18px;
}

[data-testid="stSidebar"] * {
    color: var(--black);
}

[data-testid="stSidebar"] h1 {
    font-size: 29px;
    font-weight: 800;
    letter-spacing: -1.5px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] > label {
    font-size: 11px;
    font-weight: 800;
    color: #999999;
    letter-spacing: 1.4px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    border-radius: 11px;
    padding: 8px 10px;
    font-size: 14px;
    font-weight: 600;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #F5F5F2;
}

/* HEADINGS */

h1, h2, h3, h4 {
    color: var(--black) !important;
    font-weight: 800 !important;
    letter-spacing: -0.8px;
}

p, label {
    color: var(--black);
}

/* WALLET CARD */

.wallet-card {
    background: #191919;
    color: white;
    padding: 30px;
    border-radius: 23px;
    min-height: 210px;
    position: relative;
    overflow: hidden;
    box-shadow: 0 12px 30px rgba(0,0,0,0.09);
    margin: 12px 0 25px 0;
}

.wallet-card:after {
    content: "";
    position: absolute;
    width: 220px;
    height: 220px;
    right: -65px;
    top: -95px;
    border: 38px solid rgba(247,230,0,0.12);
    border-radius: 50%;
}

.wallet-label {
    color: #C9C9C9;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.5px;
}

.wallet-card h1 {
    color: white !important;
    font-size: 39px;
    margin: 20px 0 12px 0;
    letter-spacing: -1.5px;
}

.wallet-card p {
    color: #D1D1D1 !important;
    font-size: 13px;
}

.wallet-brand {
    position: absolute;
    right: 30px;
    bottom: 20px;
    color: var(--yellow);
    font-size: 15px;
    font-weight: 800;
    letter-spacing: 2px;
}

/* METRICS */

[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border: 1px solid var(--border);
    border-radius: 16px;
}

[data-testid="stMetricLabel"] {
    color: #777777 !important;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #171717 !important;
    font-weight: 800;
}

/* BUTTONS */

.stButton button,
.stFormSubmitButton button,
.stDownloadButton button {
    background: var(--yellow);
    color: var(--black);
    border: none;
    border-radius: 12px;
    min-height: 44px;
    font-weight: 800;
    transition: 0.2s ease;
}

.stButton button:hover,
.stFormSubmitButton button:hover,
.stDownloadButton button:hover {
    background: #E9DA00;
    color: var(--black);
    border: none;
}

/* INPUTS */

[data-baseweb="select"] > div {
    border-radius: 10px;
    background: white;
}

input, textarea {
    border-radius: 10px !important;
}

/* DATA TABLE */

[data-testid="stDataFrame"] {
    border: 1px solid var(--border);
    border-radius: 14px;
    overflow: hidden;
}

/* DIVIDERS */

hr {
    border-color: var(--border);
}

/* ALERTS */

[data-testid="stAlert"] {
    border-radius: 12px;
}

/* HIDE STREAMLIT BRANDING */

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# ============================================================
# STUDENT ACCOUNTS
# ============================================================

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

PAGES = [
    "Dashboard",
    "My Wallet",
    "Send Money",
    "Campus Payments",
    "University Fees",
    "Transactions",
    "Analytics",
    "Revenue Simulation"
]


# ============================================================
# INITIAL TRANSACTIONS
# ============================================================

def initial_transactions():

    data = [
        ("TXN1001", "Campus Cafeteria", "Food", -450, "Campus Payment", "Completed", "L1F23BBAM0052", "2026-12-02"),
        ("TXN1002", "Wallet Top-up", "Top-up", 5000, "Add Money", "Completed", "L1F23BBAM0052", "2026-12-03"),
        ("TXN1003", "UCP Bookstore", "Books & Stationery", -850, "Campus Payment", "Completed", "L1F23BBAM0052", "2026-12-05"),
        ("TXN1004", "Transfer to Rana Zohab Ahmed", "Transfer", -700, "Transfer", "Completed", "L1F23BBAM0052", "2026-12-07"),
        ("TXN1005", "Printing Shop", "Printing", -250, "Campus Payment", "Completed", "L1F23BBAM0052", "2026-12-09"),
        ("TXN1006", "Family Transfer", "Received", 3000, "Received", "Completed", "L1F23BBAM0052", "2026-12-11"),
        ("TXN1007", "Campus Coffee Shop", "Food", -320, "Campus Payment", "Completed", "L1F23BBAM0052", "2026-12-13"),
        ("TXN1008", "University Fee", "Education", -2000, "Fee Payment", "Completed", "L1F23BBAM0052", "2026-12-15")
    ]

    return pd.DataFrame(
        data,
        columns=[
            "Transaction ID",
            "Description",
            "Category",
            "Amount",
            "Type",
            "Status",
            "Student ID",
            "Date"
        ]
    )


# ============================================================
# SESSION STATE
# ============================================================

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

if "student_selector" not in st.session_state:
    st.session_state.student_selector = st.session_state.active_student

if st.session_state.student_selector not in STUDENTS:
    st.session_state.student_selector = st.session_state.active_student

if "txn_counter" not in st.session_state:
    st.session_state.txn_counter = 2001

if "navigation" not in st.session_state:
    st.session_state.navigation = "Dashboard"

if "budgets" not in st.session_state:
    st.session_state.budgets = {
        "Food": 5000,
        "Books & Stationery": 3000,
        "Printing": 1500,
        "Transport": 2500,
        "Education": 10000,
        "Other": 2000
    }


# ============================================================
# HELPER FUNCTIONS
# ============================================================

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


def navigate_to(page):
    st.session_state.navigation = page


def wallet_card(student, student_id, balance):

    st.markdown(
        f"""
        <div class="wallet-card">
            <div class="wallet-label">
                YOUR AVAILABLE BALANCE
            </div>

            <h1>{money(balance)}</h1>

            <p>
                {student['name']} &nbsp; • &nbsp; {student_id}
            </p>

            <div class="wallet-brand">UniPay</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def transaction_card(description, category, amount, transaction_date):

    amount = float(amount)

    if amount >= 0:
        amount_color = "#16864B"
        amount_text = f"+{money(amount)}"
        symbol = "↙"
    else:
        amount_color = "#171717"
        amount_text = f"-{money(abs(amount))}"
        symbol = "↗"

    st.markdown(
        f"""
        <div style="
            background:white;
            border:1px solid #EAEAE6;
            border-radius:14px;
            padding:15px;
            margin-bottom:9px;
            display:flex;
            align-items:center;
            justify-content:space-between;
        ">
            <div style="display:flex;align-items:center;gap:12px;">
                <div style="
                    background:#F7F7F5;
                    width:40px;
                    height:40px;
                    border-radius:50%;
                    display:flex;
                    align-items:center;
                    justify-content:center;
                    font-size:18px;
                    font-weight:800;
                ">{symbol}</div>

                <div>
                    <div style="font-weight:700;font-size:13px;">
                        {description}
                    </div>
                    <div style="color:#888;font-size:11px;margin-top:4px;">
                        {category} • {transaction_date}
                    </div>
                </div>
            </div>

            <div style="
                color:{amount_color};
                font-weight:800;
                font-size:13px;
                white-space:nowrap;
            ">
                {amount_text}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# ACTIVE STUDENT INFORMATION
# ============================================================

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

student_txns = student_txns.sort_values(
    "Date",
    ascending=False
)


# ============================================================
# SIDEBAR NAVIGATION
# ============================================================

with st.sidebar:

    st.markdown("# UniPay")

    st.markdown(
        """
        <div style="
            display:inline-block;
            background:#F7E600;
            color:#171717;
            padding:5px 11px;
            border-radius:20px;
            font-size:10px;
            font-weight:800;
            letter-spacing:1px;
        ">
            STUDENT WALLET
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")
    st.write("")

    st.markdown("**YOUR ACCOUNT**")

    student_ids = list(STUDENTS.keys())

    selected_id = st.selectbox(
        "Select student",
        student_ids,
        format_func=lambda x: (
            f"{STUDENTS[x]['name']} ({x})"
        ),
        key="student_selector"
    )

    if selected_id != active_id:
        st.session_state.active_student = selected_id
        st.rerun()

    st.caption(student["program"])

    st.divider()

    page = st.radio(
        "MENU",
        PAGES,
        key="navigation",
        label_visibility="visible"
    )

    st.divider()

    st.caption("University of Central Punjab")
    st.caption("Educational Prototype | Demo Data")


# ============================================================
# MAIN HEADER
# ============================================================

header_left, header_right = st.columns([3, 1])

with header_left:

    st.markdown(
        f"""
        <h1 style="font-size:29px;margin-bottom:0;">
            Hello, {student['name'].split()[0]} 👋
        </h1>
        <p style="color:#777;font-size:14px;margin-top:5px;">
            Welcome to your UniPay student account.
        </p>
        """,
        unsafe_allow_html=True
    )

with header_right:

    st.markdown(
        """
        <div style="text-align:right;padding-top:10px;">
            <span style="
                background:#F7E600;
                padding:9px 14px;
                border-radius:20px;
                font-size:11px;
                font-weight:800;
            ">
                UNIPAY ACCOUNT
            </span>
        </div>
        """,
        unsafe_allow_html=True
    )

st.write("")


# ============================================================
# 1. DASHBOARD
# ============================================================

if page == "Dashboard":

    total_spent = abs(
        student_txns.loc[
            student_txns["Amount"] < 0,
            "Amount"
        ].sum()
    )

    wallet_card(student, active_id, balance)

    # QUICK ACTIONS

    st.markdown("### Quick actions")

    action_cols = st.columns(4)

    quick_actions = [
        ("＋", "Add Money", "My Wallet"),
        ("↗", "Send Money", "Send Money"),
        ("▦", "Campus Pay", "Campus Payments"),
        ("▤", "Pay Fees", "University Fees")
    ]

    for col, (symbol, label, destination) in zip(
        action_cols, quick_actions
    ):
        with col:
            if st.button(
                f"{symbol}  {label}",
                key=f"quick_{destination}",
                use_container_width=True
            ):
                navigate_to(destination)
                st.rerun()

    st.write("")

    # ACCOUNT OVERVIEW

    st.markdown("### Your overview")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Available Balance",
        money(balance)
    )

    c2.metric(
        "Total Spending",
        money(total_spent)
    )

    c3.metric(
        "Transactions",
        len(student_txns)
    )

    st.write("")

    # RECENT ACTIVITY

    left, right = st.columns([1.5, 1])

    with left:

        st.markdown("### Recent activity")

        if student_txns.empty:

            st.info("Your transactions will appear here.")

        else:

            for _, txn in student_txns.head(6).iterrows():

                txn_date = (
                    txn["Date"].strftime("%d %b %Y")
                    if pd.notna(txn["Date"])
                    else "Date unavailable"
                )

                transaction_card(
                    txn["Description"],
                    txn["Category"],
                    txn["Amount"],
                    txn_date
                )

    with right:

        st.markdown("### Spending breakdown")

        spending = student_txns[
            student_txns["Amount"] < 0
        ].copy()

        if spending.empty:

            st.info("Your spending chart will appear here.")

        else:

            spending["Spent"] = spending["Amount"].abs()

            category_data = spending.groupby(
                "Category",
                as_index=False
            )["Spent"].sum()

            fig = px.pie(
                category_data,
                names="Category",
                values="Spent",
                hole=0.70
            )

            fig.update_layout(
                margin=dict(t=10, b=10, l=5, r=5),
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                legend_title_text="",
                font=dict(family="DM Sans")
            )

            st.plotly_chart(
                fig,
                use_container_width=True,
                config={"displayModeBar": False}
            )


# ============================================================
# 2. MY WALLET
# ============================================================

elif page == "My Wallet":

    st.markdown("## My Wallet")

    wallet_card(student, active_id, balance)

    st.markdown("### Add money to your wallet")

    st.write(
        "Simulate adding money to your UniPay student account."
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

        submitted = st.form_submit_button(
            "Add Funds",
            use_container_width=True
        )

    if submitted:

        if amount <= 0:

            st.error("Enter a valid amount.")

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
        "This is a simulated wallet top-up. "
        "No actual funds are transferred."
    )


# ============================================================
# 3. SEND MONEY
# ============================================================

elif page == "Send Money":

    st.markdown("## Send Money")

    st.write(
        "Transfer money to another UniPay student."
    )

    wallet_card(student, active_id, balance)

    recipients = [
        sid for sid in STUDENTS
        if sid != active_id
    ]

    st.markdown("### Transfer details")

    with st.form("transfer_form"):

        recipient_id = st.selectbox(
            "Select Recipient",
            recipients,
            format_func=lambda x: (
                f"{STUDENTS[x]['name']} ({x})"
            )
        )

        amount = st.number_input(
            "Transfer Amount (PKR)",
            min_value=100.0,
            max_value=100000.0,
            value=500.0,
            step=100.0
        )

        note = st.text_input(
            "Payment Note",
            placeholder="e.g. Lunch contribution"
        )

        submitted = st.form_submit_button(
            "Confirm Transfer",
            use_container_width=True
        )

    if submitted:

        if amount <= 0:

            st.error("Enter a valid transfer amount.")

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
                f"{money(amount)} transferred successfully (simulation)."
            )

            st.rerun()


# ============================================================
# 4. CAMPUS PAYMENTS
# ============================================================

elif page == "Campus Payments":

    st.markdown("## Campus Payments")

    st.write(
        "Pay participating campus merchants using your UniPay wallet."
    )

    wallet_card(student, active_id, balance)

    st.markdown("### Select a merchant")

    with st.form("campus_payment_form"):

        merchant = st.selectbox(
            "Campus Merchant",
            list(MERCHANTS.keys())
        )

        st.markdown("**Merchant payment QR code**")

        st.image(
            "https://api.qrserver.com/v1/create-qr-code/"
            "?size=180x180&data=UNIPAY-UCP-DEMO-MERCHANT",
            width=180,
            caption="Demo QR Code - Not connected to a payment network"
        )

        amount = st.number_input(
            "Payment Amount (PKR)",
            min_value=10.0,
            max_value=50000.0,
            value=250.0,
            step=10.0
        )

        submitted = st.form_submit_button(
            "Pay Merchant",
            use_container_width=True
        )

    if submitted:

        if amount <= 0:

            st.error("Enter a valid amount.")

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
                f"Payment of {money(amount)} to {merchant} completed (simulation)."
            )

            st.rerun()

    st.caption(
        "Actual QR payments would require an authorized payment partner."
    )


# ============================================================
# 5. UNIVERSITY FEES
# ============================================================

elif page == "University Fees":

    st.markdown("## University Fee Payments")

    st.write(
        "Pay selected university charges through your student wallet."
    )

    wallet_card(student, active_id, balance)

    st.markdown("### Fee payment details")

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
            "Fee Amount (PKR)",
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
            "Pay University Fee",
            use_container_width=True
        )

    if submitted:

        if not reference.strip():

            st.error("Enter your fee voucher reference.")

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
                f"{fee_type} payment of {money(fee_amount)} recorded (simulation)."
            )

            st.rerun()


# ============================================================
# 6. TRANSACTIONS
# ============================================================

elif page == "Transactions":

    st.markdown("## Transaction History")

    st.write(
        "View and search your UniPay account activity."
    )

    wallet_card(student, active_id, balance)

    if student_txns.empty:

        st.info("No transactions found.")

    else:

        f1, f2 = st.columns(2)

        transaction_types = (
            ["All"]
            + sorted(
                student_txns["Type"].dropna().unique().tolist()
            )
        )

        selected_type = f1.selectbox(
            "Filter by Type",
            transaction_types
        )

        search = f2.text_input(
            "Search Transactions",
            placeholder="Search description..."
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

        display_data = filtered[
            [
                "Transaction ID",
                "Date",
                "Description",
                "Category",
                "Amount",
                "Type",
                "Status"
            ]
        ].copy()

        display_data["Date"] = (
            display_data["Date"].dt.strftime("%d %b %Y")
        )

        st.dataframe(
            display_data,
            use_container_width=True,
            hide_index=True
        )

        csv = filtered.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "Download Transaction History",
            data=csv,
            file_name="unipay_transactions.csv",
            mime="text/csv"
        )


# ============================================================
# 7. ANALYTICS
# ============================================================

elif page == "Analytics":

    st.markdown("## Spending Analytics")

    st.write(
        "Understand your spending habits and manage your monthly budget."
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

        total_spent = category_data["Spent"].sum()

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
                use_container_width=True,
                config={"displayModeBar": False}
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
                    f"**{category}** — "
                    f"{money(spent)} / {money(budget)}"
                )

                progress = (
                    min(spent / budget, 1.0)
                    if budget > 0 else 0.0
                )

                st.progress(progress)

                if spent > budget:

                    st.warning(
                        f"You have exceeded your {category.lower()} budget."
                    )

        st.write("")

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
                "Save Budgets",
                use_container_width=True
            )

        if saved:

            st.session_state.budgets.update(new_budgets)

            st.success("Your budgets have been updated.")

            st.rerun()


# ============================================================
# 8. REVENUE SIMULATION
# ============================================================

elif page == "Revenue Simulation":

    st.markdown("## UniPay Revenue Simulation")

    st.write(
        "Explore how UniPay could generate revenue through "
        "merchant commissions and university service fees."
    )

    st.info(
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
            min_value=0.0,
            max_value=3.0,
            value=0.5,
            step=0.1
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

    # REVENUE CALCULATIONS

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

    st.markdown("### Estimated monthly results")

    r1, r2 = st.columns(2)
    r3, r4 = st.columns(2)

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

    revenue_data = pd.DataFrame({
        "Revenue Stream": [
            "Merchant Commission",
            "University Service Fee"
        ],
        "Amount (PKR)": [
            commission_revenue,
            university_fee
        ]
    })

    st.markdown("### Revenue breakdown")

    fig = px.bar(
        revenue_data,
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
        use_container_width=True,
        config={"displayModeBar": False}
    )

    st.caption(
        "The simulation excludes taxes and payment-partner charges "
        "not included in the operating-cost assumption."
    )


# ============================================================
# FOOTER / DISCLAIMER
# ============================================================

st.divider()

st.markdown(
    """
    <div style="
        text-align:center;
        padding:12px;
        color:#888888;
        font-size:11px;
    ">
        <b>UniPay</b> • Smart Payments for Student Life
        <br><br>
        Educational prototype using demo accounts and simulated balances.
        Not a bank and does not process actual payments.
        A production service would require university agreements
        and an appropriately authorized financial partner.
    </div>
    """,
    unsafe_allow_html=True
)
