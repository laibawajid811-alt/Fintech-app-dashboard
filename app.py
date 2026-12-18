
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

# -------------------------------------------------
# UniPay - Student Digital Wallet Prototype
# -------------------------------------------------

st.set_page_config(
    page_title="UniPay | Student Wallet",
    page_icon="💳",
    layout="wide"
)

# ---------------- BLUE DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #cce4ff 0%, #e8f3ff 50%, #b8d9ff 100%);
    color: #102d50;
}

[data-testid="stHeader"] {
    background: rgba(0, 60, 130, 0.08);
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #073b78, #041f45);
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.brand {
    color: #0755a5;
    font-size: 2.6rem;
    font-weight: 850;
}

.wallet-card {
    background: linear-gradient(125deg, #06366f, #0878d1);
    color: white;
    padding: 30px;
    border-radius: 18px;
    box-shadow: 0 8px 24px rgba(0, 55, 120, 0.18);
}

.wallet-card h1,
.wallet-card p,
.wallet-card div {
    color: white !important;
}

div.stButton > button,
div.stFormSubmitButton > button {
    background-color: #0868bd;
    color: white;
    border-radius: 9px;
    border: none;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background-color: #034b91;
    color: white;
}

[data-testid="stMetric"] {
    background: rgba(255,255,255,0.75);
    border: 1px solid rgba(8,104,189,0.15);
    padding: 14px;
    border-radius: 12px;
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

    st.markdown("## 💳 UniPay")

    st.caption("SMART PAYMENTS FOR STUDENT LIFE")

    st.divider()

    st.markdown("**Demo Student Account**")

    student_ids = list(STUDENTS.keys())

    selected_id = st.selectbox(
        "Select Student",
        student_ids,
        format_func=lambda x:
        f"{STUDENTS[x]['name']} ({x})",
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

    st.caption("University of Central Punjab")

    st.caption("Educational Prototype | Demo Data")


# ---------------- HEADER ----------------

st.markdown(
    '<p class="brand">UniPay</p>',
    unsafe_allow_html=True
)

st.markdown("Smart Payments for Student Life.")

st.caption(
    f"University of Central Punjab | Student ID: {active_id}"
)

st.divider()


# =================================================
# 1. DASHBOARD
# =================================================

if page == "Dashboard":

    st.subheader(
        f"Welcome, {student['name'].split()[0]} 👋"
    )

    st.write("Here is your student wallet overview.")

    c1, c2, c3 = st.columns(3)

    total_spent = abs(
        student_txns.loc[
            student_txns["Amount"] < 0,
            "Amount"
        ].sum()
    )

    c1.metric("Available Balance", money(balance))

    c2.metric("Recorded Spending", money(total_spent))

    c3.metric("Transactions", len(student_txns))

    st.markdown(
        f"""
        <div class="wallet-card">
            <div>AVAILABLE WALLET BALANCE</div>
            <h1>{money(balance)}</h1>
            <p>{student['name']} | {active_id}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    left, right = st.columns([1.4, 1])

    with left:

        st.subheader("Recent Transactions")

        if student_txns.empty:

            st.info("No transactions yet.")

        else:

            st.dataframe(
                student_txns[
                    [
                        "Date",
                        "Description",
                        "Type",
                        "Amount",
                        "Status"
                    ]
                ].head(6),
                use_container_width=True,
                hide_index=True
            )

    with right:

        st.subheader("Spending by Category")

        spending = student_txns[
            student_txns["Amount"] < 0
        ].copy()

        if spending.empty:

            st.info("Your spending chart will appear here.")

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
                hole=0.55
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )


# =================================================
# 2. MY WALLET
# =================================================

elif page == "My Wallet":

    st.subheader("My Wallet")

    st.metric("Available Balance", money(balance))

    st.markdown("### Add Money")

    st.write("Simulate adding funds to your UniPay wallet.")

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

            st.error("Enter an amount greater than zero.")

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

    st.subheader("Send Money")

    st.write("Transfer simulated funds to another UniPay student.")

    recipients = [
        sid for sid in STUDENTS if sid != active_id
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

        submitted = st.form_submit_button("Confirm Transfer")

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

    st.metric("Your Current Balance", money(balance))


# =================================================
# 4. CAMPUS PAYMENTS
# =================================================

elif page == "Campus Payments":

    st.subheader("Campus Payments")

    st.write(
        "Make a simulated payment to a participating "
        "UCP campus merchant."
    )

    with st.form("campus_payment_form"):

        merchant = st.selectbox(
            "Select Merchant",
            list(MERCHANTS.keys())
        )

        st.markdown("**Merchant Payment Method: QR Code**")

        st.image(
            "https://api.qrserver.com/v1/create-qr-code/"
            "?size=150x150&data=UNIPAY-UCP-DEMO-MERCHANT",
            width=150,
            caption="Demo QR Code - Not connected to a payment network"
        )

        amount = st.number_input(
            "Payment Amount (PKR)",
            min_value=10.0,
            max_value=50000.0,
            value=250.0,
            step=10.0
        )

        submitted = st.form_submit_button("Pay Merchant")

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
                "(simulation)."
            )

            st.rerun()

    st.caption(
        "Real merchant QR payments would require an authorized "
        "payment partner."
    )


# =================================================
# 5. UNIVERSITY FEES
# =================================================

elif page == "University Fees":

    st.subheader("University Fee Payments")

    st.write("Simulate payment of selected university charges.")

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

        submitted = st.form_submit_button("Pay University Fee")

    if submitted:

        if not reference.strip():

            st.error("Enter a fee voucher or reference number.")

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

    st.subheader("Transaction History")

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

        search = f2.text_input("Search Description")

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

        csv = filtered.to_csv(index=False).encode("utf-8")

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

    st.subheader("Spending Analytics")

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
                xaxis_title=""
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
                    min(spent / budget, 1.0) if budget else 0.0
                )

                if spent > budget:

                    st.warning(
                        f"You have exceeded your {category.lower()} budget."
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

            saved = st.form_submit_button("Save Budgets")

        if saved:

            st.session_state.budgets.update(new_budgets)

            st.success("Budgets updated.")

            st.rerun()


# =================================================
# 8. REVENUE SIMULATION
# =================================================

elif page == "Revenue Simulation":

    st.subheader("UniPay Revenue Simulation")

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
        active_students *
        transactions_per_student *
        average_amount
    )

    commission_revenue = (
        volume * commission_rate / 100
    )

    total_revenue = commission_revenue + university_fee

    operating_result = total_revenue - operating_cost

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
        delta="Surplus" if operating_result >= 0 else "Deficit"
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

    fig.update_layout(showlegend=False)

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.info(
        "The simulation excludes taxes and payment-partner charges "
        "not included in the operating-cost assumption."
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
