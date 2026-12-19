
import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime
from pathlib import Path

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="MealMint | Food Meets Finance",
    page_icon="🥑",
    layout="wide",
    initial_sidebar_state="expanded"
)

DB = "mealmint.db"

# =====================================================
# BRANDING & CUSTOM CSS
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #F5F8F5;
    color: #173C36;
}

[data-testid="stSidebar"] {
    background: #173C36;
}

[data-testid="stSidebar"] * {
    color: #F5F8F5 !important;
}

h1, h2, h3 {
    font-family: 'Manrope', sans-serif !important;
    font-weight: 800 !important;
    color: #173C36;
}

.hero {
    background: linear-gradient(120deg, #173C36, #236B58);
    padding: 32px;
    border-radius: 24px;
    color: white;
    margin-bottom: 24px;
}

.hero h1 {
    color: white !important;
    font-size: 38px;
    margin-bottom: 5px;
}

.hero p {
    color: #D8F2E8;
    font-size: 15px;
}

.metric-card {
    background: white;
    padding: 22px;
    border-radius: 18px;
    border: 1px solid #E4EEE8;
    box-shadow: 0 5px 18px rgba(23,60,54,0.04);
    min-height: 115px;
}

.metric-label {
    color: #71827B;
    font-size: 13px;
    font-weight: 600;
}

.metric-value {
    color: #173C36;
    font-size: 27px;
    font-weight: 800;
    margin-top: 8px;
}

.food-card {
    background: white;
    padding: 18px;
    border-radius: 20px;
    border: 1px solid #E5EEE9;
    margin-bottom: 12px;
}

.food-emoji {
    font-size: 35px;
}

.tag {
    display: inline-block;
    background: #DDF4EA;
    color: #237B5D;
    padding: 5px 11px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 800;
}

.section-label {
    color: #28A879;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1.5px;
    text-transform: uppercase;
}

div.stButton > button {
    background: #28A879;
    color: white;
    border: none;
    border-radius: 12px;
    padding: 10px 18px;
    font-weight: 800;
    min-height: 42px;
    transition: 0.2s;
}

div.stButton > button:hover {
    background: #173C36;
    color: white;
    border: none;
}

.stTextInput input, .stNumberInput input,
.stSelectbox div[data-baseweb="select"],
.stTextArea textarea {
    border-radius: 12px !important;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 16px;
    border: 1px solid #E5EEE9;
}

hr {
    border-color: #E2EBE5;
}

.small-muted {
    color: #71827B;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# DATABASE
# =====================================================

def connect():
    return sqlite3.connect(DB, check_same_thread=False)

def init_db():
    con = connect()
    cur = con.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS restaurants (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        category TEXT,
        rating REAL,
        delivery_time TEXT,
        active INTEGER DEFAULT 1
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS menu (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        restaurant_id INTEGER,
        item TEXT,
        description TEXT,
        price REAL,
        emoji TEXT,
        available INTEGER DEFAULT 1
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer TEXT,
        restaurant TEXT,
        items TEXT,
        total REAL,
        status TEXT,
        payment_method TEXT,
        created_at TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS wallets (
        username TEXT PRIMARY KEY,
        balance REAL DEFAULT 0
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        transaction_type TEXT,
        amount REAL,
        description TEXT,
        created_at TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS deliveries (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        order_id INTEGER,
        rider TEXT,
        status TEXT DEFAULT 'Available',
        earnings REAL DEFAULT 100
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS flex_records (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        amount REAL,
        installments INTEGER,
        installment_amount REAL,
        created_at TEXT
    )
    """)

    con.commit()

    # Seed demo data only when database is empty
    cur.execute("SELECT COUNT(*) FROM restaurants")
    if cur.fetchone()[0] == 0:

        restaurants = [
            ("Mint Kitchen", "Healthy & Fresh", 4.8, "25-35 min", 1),
            ("The Bun Theory", "Burgers & Fast Food", 4.7, "30-40 min", 1),
            ("Spice Route", "Pakistani", 4.6, "25-35 min", 1),
            ("Pasta District", "Italian", 4.5, "30-40 min", 1),
            ("Chai & Crumbs", "Cafe & Desserts", 4.9, "20-30 min", 1),
            ("Green Bowl Co.", "Healthy Food", 4.7, "20-30 min", 1)
        ]

        cur.executemany("""
        INSERT INTO restaurants (name, category, rating, delivery_time, active)
        VALUES (?, ?, ?, ?, ?)
        """, restaurants)

        menus = [
            (1, "Chicken Avocado Bowl", "Fresh greens, chicken and avocado", 850, "🥑", 1),
            (1, "Grilled Chicken Salad", "Grilled chicken with fresh vegetables", 720, "🥗", 1),
            (1, "Mint Smoothie", "Refreshing mint and fruit smoothie", 350, "🥤", 1),
            (2, "Classic Smash Burger", "Juicy beef patty with cheese", 950, "🍔", 1),
            (2, "Crispy Chicken Burger", "Crispy chicken with special sauce", 750, "🍗", 1),
            (2, "Loaded Fries", "Fries with cheese and sauces", 450, "🍟", 1),
            (3, "Chicken Biryani", "Traditional aromatic chicken biryani", 550, "🍛", 1),
            (3, "Chicken Karahi", "Desi chicken karahi", 1250, "🍲", 1),
            (3, "Seekh Kebab", "Grilled kebabs with chutney", 650, "🥙", 1),
            (4, "Alfredo Pasta", "Creamy white sauce pasta", 850, "🍝", 1),
            (4, "Arrabbiata Pasta", "Spicy tomato-based pasta", 750, "🍝", 1),
            (5, "Iced Latte", "Chilled espresso and milk", 450, "☕", 1),
            (5, "Chocolate Brownie", "Warm chocolate brownie", 380, "🍫", 1),
            (6, "Protein Power Bowl", "Protein-rich fresh bowl", 900, "🥗", 1),
            (6, "Fresh Fruit Bowl", "Seasonal fruit selection", 500, "🍓", 1)
        ]

        cur.executemany("""
        INSERT INTO menu
        (restaurant_id, item, description, price, emoji, available)
        VALUES (?, ?, ?, ?, ?, ?)
        """, menus)

    # Demo wallets
    for username, balance in [
        ("Laiba", 5000),
        ("Customer", 3500),
        ("Restaurant", 0),
        ("Rider", 0),
        ("Admin", 0)
    ]:
        cur.execute("""
        INSERT OR IGNORE INTO wallets (username, balance)
        VALUES (?, ?)
        """, (username, balance))

    con.commit()
    con.close()

init_db()

# =====================================================
# DATABASE HELPERS
# =====================================================

def query(sql, params=()):
    con = connect()
    df = pd.read_sql_query(sql, con, params=params)
    con.close()
    return df

def execute(sql, params=()):
    con = connect()
    cur = con.cursor()
    cur.execute(sql, params)
    con.commit()
    result = cur.lastrowid
    con.close()
    return result

def wallet_balance(username):
    df = query("SELECT balance FROM wallets WHERE username=?", (username,))
    return float(df.iloc[0]["balance"]) if not df.empty else 0

def update_wallet(username, amount):
    execute("""
    INSERT OR IGNORE INTO wallets (username, balance) VALUES (?, 0)
    """, (username,))
    execute("""
    UPDATE wallets SET balance = balance + ? WHERE username=?
    """, (amount, username))

def record_transaction(username, t_type, amount, description):
    execute("""
    INSERT INTO transactions
    (username, transaction_type, amount, description, created_at)
    VALUES (?, ?, ?, ?, ?)
    """, (username, t_type, amount, description,
          datetime.now().strftime("%d %b %Y, %I:%M %p")))

def money(amount):
    return f"Rs. {amount:,.0f}"

def metric_card(label, value, note=""):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="small-muted">{note}</div>
    </div>
    """, unsafe_allow_html=True)

def hero(title, subtitle):
    st.markdown(f"""
    <div class="hero">
        <div class="section-label" style="color:#B8E8D7">MEALMINT EXPERIENCE</div>
        <h1>{title}</h1>
        <p>{subtitle}</p>
    </div>
    """, unsafe_allow_html=True)

# =====================================================
# SESSION STATE
# =====================================================

if "cart" not in st.session_state:
    st.session_state.cart = []

if "selected_restaurant" not in st.session_state:
    st.session_state.selected_restaurant = None

if "page" not in st.session_state:
    st.session_state.page = "Home"

if "customer_name" not in st.session_state:
    st.session_state.customer_name = "Laiba"

# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:
    st.markdown("# 🥑 MealMint")
    st.caption("ORDER FOOD. PAY SMART.")
    st.markdown("---")

    role = st.selectbox(
        "Choose dashboard",
        ["Customer", "Restaurant", "Delivery Partner", "Admin"]
    )

    if role == "Customer":
        username = st.text_input("Customer name", value="Laiba")
        pages = [
            "Home", "Explore Food", "My Cart", "My Orders",
            "My Wallet", "MealMint Flex", "Transaction History"
        ]
    elif role == "Restaurant":
        username = "Restaurant"
        pages = ["Restaurant Overview", "Manage Menu", "Incoming Orders"]
    elif role == "Delivery Partner":
        username = "Rider"
        pages = ["Rider Dashboard", "Available Deliveries", "My Earnings"]
    else:
        username = "Admin"
        pages = ["Admin Overview", "All Orders", "Transactions", "Platform Data"]

    st.session_state.customer_name = username

    st.markdown("---")
    selected_page = st.radio("NAVIGATION", pages)
    st.session_state.page = selected_page

    st.markdown("---")
    st.caption("MealMint Demo Prototype")
    st.caption("Payments and credit are simulated.")

# =====================================================
# CUSTOMER DASHBOARD
# =====================================================

if role == "Customer":

    balance = wallet_balance(username)

    if selected_page == "Home":
        hero("Good food. Smarter money.", "Your favourite meals, delivered with a smarter way to pay.")

        c1, c2, c3 = st.columns(3)
        with c1:
            metric_card("WALLET BALANCE", money(balance), "Available demo balance")
        with c2:
            metric_card("CART ITEMS", str(len(st.session_state.cart)), "Ready for checkout")
        with c3:
            metric_card("DELIVERY", "30 min", "Average estimated time")

        st.markdown("### ✨ Discover something delicious")
        st.markdown("Fresh picks from restaurants on MealMint.")

        restaurants = query("SELECT * FROM restaurants WHERE active=1")

        cols = st.columns(3)
        for i, row in restaurants.iterrows():
            with cols[i % 3]:
                st.markdown(f"""
                <div class="food-card">
                    <div class="food-emoji">🍽️</div>
                    <h3>{row['name']}</h3>
                    <div class="tag">{row['category']}</div>
                    <p>⭐ {row['rating']} &nbsp; • &nbsp; {row['delivery_time']}</p>
                </div>
                """, unsafe_allow_html=True)

                if st.button("Explore menu", key=f"home_{row['id']}"):
                    st.session_state.selected_restaurant = int(row["id"])
                    st.session_state.page = "Explore Food"
                    st.rerun()

        st.markdown("### 💚 Why MealMint?")
        a, b, c = st.columns(3)
        with a:
            metric_card("SMART PAYMENTS", "01", "Pay through your MealMint wallet")
        with b:
            metric_card("FLEXIBLE SPENDING", "02", "Explore simulated instalment options")
        with c:
            metric_card("FOOD + FINANCE", "03", "Everything in one experience")

    elif selected_page == "Explore Food":
        hero("Explore restaurants", "Find your next favourite meal.")

        restaurants = query("SELECT * FROM restaurants WHERE active=1")

        selected_name = st.selectbox(
            "Choose a restaurant",
            restaurants["name"].tolist(),
            index=(
                restaurants.index[
                    restaurants["id"] == st.session_state.selected_restaurant
                ][0]
                if st.session_state.selected_restaurant in restaurants["id"].values
                else 0
            )
        )

        restaurant = restaurants[restaurants["name"] == selected_name].iloc[0]
        st.session_state.selected_restaurant = int(restaurant["id"])

        st.markdown(f"### {selected_name}")
        st.caption(f"⭐ {restaurant['rating']}  •  {restaurant['category']}  •  {restaurant['delivery_time']}")

        items = query("""
        SELECT * FROM menu
        WHERE restaurant_id=? AND available=1
        """, (int(restaurant["id"]),))

        cols = st.columns(2)

        for i, item in items.iterrows():
            with cols[i % 2]:
                st.markdown(f"""
                <div class="food-card">
                    <div class="food-emoji">{item['emoji']}</div>
                    <h3>{item['item']}</h3>
                    <p class="small-muted">{item['description']}</p>
                    <h3>{money(item['price'])}</h3>
                </div>
                """, unsafe_allow_html=True)

                quantity = st.number_input(
                    "Quantity",
                    min_value=1,
                    max_value=10,
                    value=1,
                    key=f"qty_{item['id']}"
                )

                if st.button("＋ Add to cart", key=f"add_{item['id']}"):
                    for _ in range(int(quantity)):
                        st.session_state.cart.append({
                            "restaurant": selected_name,
                            "item": item["item"],
                            "price": float(item["price"])
                        })
                    st.success(f"{item['item']} added to your cart!")

    elif selected_page == "My Cart":
        hero("Your shopping bag", "Review your order before checkout.")

        cart = st.session_state.cart

        if not cart:
            st.info("Your cart is empty. Explore restaurants to add something delicious.")
        else:
            cart_df = pd.DataFrame(cart)
            st.dataframe(cart_df, use_container_width=True, hide_index=True)

            restaurant_names = set(x["restaurant"] for x in cart)

            if len(restaurant_names) > 1:
                st.warning("Please order from one restaurant at a time. Clear your cart to start another restaurant order.")
            else:
                subtotal = sum(x["price"] for x in cart)
                delivery_fee = 150
                total = subtotal + delivery_fee

                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("### Order summary")
                    st.write("Subtotal:", money(subtotal))
                    st.write("Delivery fee:", money(delivery_fee))
                    st.markdown(f"## Total: {money(total)}")

                with col2:
                    st.markdown("### Payment method")
                    payment = st.radio(
                        "Choose payment",
                        ["MealMint Wallet", "Cash on Delivery"]
                    )

                    if payment == "MealMint Wallet":
                        st.caption(f"Available balance: {money(balance)}")

                if st.button("Place my order", use_container_width=True):
                    if payment == "MealMint Wallet" and balance < total:
                        st.error("Insufficient wallet balance. Please top up your wallet.")
                    else:
                        item_summary = ", ".join(
                            [f"{x['item']} x1" for x in cart]
                        )

                        order_id = execute("""
                        INSERT INTO orders
                        (customer, restaurant, items, total, status, payment_method, created_at)
                        VALUES (?, ?, ?, ?, ?, ?, ?)
                        """, (
                            username,
                            list(restaurant_names)[0],
                            item_summary,
                            total,
                            "Confirmed",
                            payment,
                            datetime.now().strftime("%d %b %Y, %I:%M %p")
                        ))

                        if payment == "MealMint Wallet":
                            update_wallet(username, -total)
                            record_transaction(
                                username, "Payment", -total,
                                f"Payment for order #{order_id}"
                            )

                        execute("""
                        INSERT INTO deliveries (order_id, rider, status, earnings)
                        VALUES (?, ?, ?, ?)
                        """, (order_id, "Unassigned", "Available", 100))

                        st.session_state.cart = []
                        st.success(f"Order #{order_id} placed successfully!")
                        st.balloons()

            if st.button("Clear cart"):
                st.session_state.cart = []
                st.rerun()

    elif selected_page == "My Orders":
        hero("Your orders", "Keep track of every delicious delivery.")

        orders = query("""
        SELECT * FROM orders
        WHERE customer=?
        ORDER BY id DESC
        """, (username,))

        if orders.empty:
            st.info("You haven't placed any orders yet.")
        else:
            for _, order in orders.iterrows():
                with st.container(border=True):
                    st.markdown(f"### Order #{order['id']} — {order['restaurant']}")
                    st.write(order["items"])
                    c1, c2, c3 = st.columns(3)
                    c1.metric("Amount", money(order["total"]))
                    c2.metric("Status", order["status"])
                    c3.metric("Payment", order["payment_method"])
                    st.caption(order["created_at"])

    elif selected_page == "My Wallet":
        hero("Your MealMint wallet", "Your money, your control.")

        c1, c2 = st.columns([2, 1])
        with c1:
            st.markdown(f"""
            <div class="hero">
                <p>AVAILABLE BALANCE</p>
                <h1>{money(balance)}</h1>
                <p>MealMint digital wallet • Demo account</p>
            </div>
            """, unsafe_allow_html=True)

        with c2:
            st.markdown("### Quick top-up")
            amount = st.number_input("Amount (PKR)", min_value=100, max_value=50000, value=1000, step=100)

            if st.button("＋ Add money", use_container_width=True):
                update_wallet(username, amount)
                record_transaction(username, "Top-up", amount, "Wallet top-up")
                st.success("Demo wallet topped up!")
                st.rerun()

        st.markdown("### Recent wallet activity")
        tx = query("""
        SELECT * FROM transactions
        WHERE username=?
        ORDER BY id DESC LIMIT 8
        """, (username,))

        if tx.empty:
            st.info("No transactions yet.")
        else:
            st.dataframe(tx, use_container_width=True, hide_index=True)

    elif selected_page == "MealMint Flex":
        hero("MealMint Flex", "More flexibility at checkout.")

        st.markdown("""
        <div class="food-card">
            <span class="tag">SIMULATED FINANCE FEATURE</span>
            <h2>Enjoy now. Plan your payments.</h2>
            <p>Explore an educational instalment calculator for your food order.</p>
        </div>
        """, unsafe_allow_html=True)

        amount = st.number_input(
            "Order amount (PKR)",
            min_value=500,
            max_value=50000,
            value=5000,
            step=500
        )

        installments = st.select_slider(
            "Number of instalments",
            options=[2, 3, 4, 6]
        )

        fee_rate = 0.05
        total_payable = amount * (1 + fee_rate)
        installment_amount = total_payable / installments

        c1, c2, c3 = st.columns(3)
        with c1:
            metric_card("ORDER AMOUNT", money(amount))
        with c2:
            metric_card("SIMULATED FEE", money(amount * fee_rate))
        with c3:
            metric_card("PER INSTALMENT", money(installment_amount))

        st.markdown(f"### Total payable: {money(total_payable)}")
        st.caption("Illustrative calculation only. This does not represent an actual credit offer.")

        if st.button("Save demo calculation"):
            execute("""
            INSERT INTO flex_records
            (username, amount, installments, installment_amount, created_at)
            VALUES (?, ?, ?, ?, ?)
            """, (
                username, amount, installments, installment_amount,
                datetime.now().strftime("%d %b %Y, %I:%M %p")
            ))
            st.success("Your demo calculation has been saved.")

        flex = query("""
        SELECT * FROM flex_records WHERE username=?
        ORDER BY id DESC
        """, (username,))

        if not flex.empty:
            st.markdown("### Saved calculations")
            st.dataframe(flex, use_container_width=True, hide_index=True)

    elif selected_page == "Transaction History":
        hero("Transaction history", "A clear view of your MealMint activity.")

        tx = query("""
        SELECT * FROM transactions
        WHERE username=?
        ORDER BY id DESC
        """, (username,))

        if tx.empty:
            st.info("Your transaction history will appear here.")
        else:
            st.dataframe(tx, use_container_width=True, hide_index=True)

# =====================================================
# RESTAURANT DASHBOARD
# =====================================================

elif role == "Restaurant":

    if selected_page == "Restaurant Overview":
        hero("Restaurant dashboard", "Manage orders, revenue and restaurant performance.")

        orders = query("SELECT * FROM orders")
        total_sales = orders["total"].sum() if not orders.empty else 0
        total_orders = len(orders)
        pending = len(orders[orders["status"] == "Confirmed"]) if not orders.empty else 0

        a, b, c = st.columns(3)
        with a:
            metric_card("TOTAL ORDERS", str(total_orders), "Orders on MealMint")
        with b:
            metric_card("ORDER VALUE", money(total_sales), "Gross order value")
        with c:
            metric_card("PENDING ORDERS", str(pending), "Awaiting processing")

        st.markdown("### Recent orders")
        if orders.empty:
            st.info("New orders will appear here.")
        else:
            st.dataframe(orders.sort_values("id", ascending=False), use_container_width=True, hide_index=True)

    elif selected_page == "Manage Menu":
        hero("Menu management", "Keep your restaurant menu fresh and updated.")

        restaurants = query("SELECT * FROM restaurants")
        restaurant = st.selectbox("Restaurant", restaurants["name"].tolist())
        restaurant_id = int(restaurants[restaurants["name"] == restaurant].iloc[0]["id"])

        items = query("SELECT * FROM menu WHERE restaurant_id=?", (restaurant_id,))
        st.dataframe(items, use_container_width=True, hide_index=True)

        st.markdown("### Add a new menu item")
        with st.form("add_menu"):
            item_name = st.text_input("Item name")
            description = st.text_input("Description")
            price = st.number_input("Price (PKR)", min_value=50, value=500)
            emoji = st.text_input("Food emoji", value="🍽️")
            submitted = st.form_submit_button("Add item")

            if submitted:
                if item_name.strip():
                    execute("""
                    INSERT INTO menu
                    (restaurant_id, item, description, price, emoji, available)
                    VALUES (?, ?, ?, ?, ?, 1)
                    """, (restaurant_id, item_name, description, price, emoji))
                    st.success("Menu item added!")
                    st.rerun()
                else:
                    st.error("Enter an item name.")

        st.markdown("### Update availability")
        if not items.empty:
            chosen = st.selectbox("Select item", items["item"].tolist())
            current = items[items["item"] == chosen].iloc[0]
            available = st.toggle("Available for orders", bool(current["available"]))

            if st.button("Save availability"):
                execute(
                    "UPDATE menu SET available=? WHERE id=?",
                    (int(available), int(current["id"]))
                )
                st.success("Availability updated.")
                st.rerun()

    elif selected_page == "Incoming Orders":
        hero("Incoming orders", "Review and update your restaurant orders.")

        orders = query("SELECT * FROM orders ORDER BY id DESC")

        if orders.empty:
            st.info("No incoming orders yet.")
        else:
            for _, order in orders.iterrows():
                with st.container(border=True):
                    st.markdown(f"### Order #{order['id']}")
                    st.write(f"Customer: **{order['customer']}**")
                    st.write(f"Items: {order['items']}")
                    st.write(f"Total: **{money(order['total'])}**")
                    new_status = st.selectbox(
                        "Update order status",
                        ["Confirmed", "Preparing", "Ready for Pickup", "Delivered", "Cancelled"],
                        index=["Confirmed", "Preparing", "Ready for Pickup", "Delivered", "Cancelled"].index(order["status"])
                        if order["status"] in ["Confirmed", "Preparing", "Ready for Pickup", "Delivered", "Cancelled"]
                        else 0,
                        key=f"restaurant_status_{order['id']}"
                    )

                    if st.button("Update order", key=f"update_order_{order['id']}"):
                        execute("UPDATE orders SET status=? WHERE id=?", (new_status, int(order["id"])))
                        st.success("Order status updated.")
                        st.rerun()

# =====================================================
# DELIVERY PARTNER DASHBOARD
# =====================================================

elif role == "Delivery Partner":

    if selected_page == "Rider Dashboard":
        hero("Delivery partner", "Your deliveries. Your earnings.")

        deliveries = query("""
        SELECT * FROM deliveries WHERE rider='Rider'
        """)

        earnings = deliveries["earnings"].sum() if not deliveries.empty else 0
        completed = len(deliveries[deliveries["status"] == "Delivered"]) if not deliveries.empty else 0

        a, b, c = st.columns(3)
        with a:
            metric_card("TOTAL EARNINGS", money(earnings))
        with b:
            metric_card("COMPLETED", str(completed))
        with c:
            metric_card("ASSIGNED DELIVERIES", str(len(deliveries)))

        st.markdown("### Your latest deliveries")
        st.dataframe(deliveries, use_container_width=True, hide_index=True)

    elif selected_page == "Available Deliveries":
        hero("Available deliveries", "Accept orders and start earning.")

        deliveries = query("""
        SELECT d.*, o.restaurant, o.customer, o.total
        FROM deliveries d
        JOIN orders o ON d.order_id=o.id
        WHERE d.status='Available'
        """)

        if deliveries.empty:
            st.info("No deliveries are currently available.")
        else:
            for _, delivery in deliveries.iterrows():
                with st.container(border=True):
                    st.markdown(f"### Delivery #{delivery['order_id']}")
                    st.write(f"Restaurant: **{delivery['restaurant']}**")
                    st.write(f"Customer: {delivery['customer']}")
                    st.write(f"Delivery earning: **{money(delivery['earnings'])}**")

                    if st.button("Accept delivery", key=f"accept_{delivery['id']}"):
                        execute("""
                        UPDATE deliveries
                        SET rider='Rider', status='Accepted'
                        WHERE id=?
                        """, (int(delivery["id"]),))
                        st.success("Delivery accepted!")
                        st.rerun()

        st.markdown("### My active deliveries")
        active = query("""
        SELECT d.*, o.restaurant, o.customer
        FROM deliveries d
        JOIN orders o ON d.order_id=o.id
        WHERE d.rider='Rider' AND d.status!='Delivered'
        """)

        if not active.empty:
            for _, delivery in active.iterrows():
                st.write(f"Order #{delivery['order_id']} — {delivery['restaurant']} — {delivery['status']}")

                if st.button("Mark as picked up", key=f"pickup_{delivery['id']}"):
                    execute("UPDATE deliveries SET status='Picked Up' WHERE id=?", (int(delivery["id"]),))
                    st.rerun()

                if st.button("Mark as delivered", key=f"deliver_{delivery['id']}"):
                    execute("UPDATE deliveries SET status='Delivered' WHERE id=?", (int(delivery["id"]),))
                    execute("UPDATE orders SET status='Delivered' WHERE id=?", (int(delivery["order_id"]),))
                    update_wallet("Rider", float(delivery["earnings"]))
                    record_transaction("Rider", "Earning", float(delivery["earnings"]), f"Delivery #{delivery['order_id']}")
                    st.success("Delivery completed. Earnings added to demo wallet.")
                    st.rerun()

    elif selected_page == "My Earnings":
        hero("My earnings", "Track your delivery income.")

        earnings = query("""
        SELECT * FROM transactions
        WHERE username='Rider'
        ORDER BY id DESC
        """)

        st.metric("Rider wallet balance", money(wallet_balance("Rider")))

        if earnings.empty:
            st.info("Complete deliveries to start earning.")
        else:
            st.dataframe(earnings, use_container_width=True, hide_index=True)

        if st.button("Withdraw demo earnings"):
            amount = wallet_balance("Rider")
            if amount > 0:
                update_wallet("Rider", -amount)
                record_transaction("Rider", "Withdrawal", -amount, "Demo earnings withdrawal")
                st.success(f"{money(amount)} withdrawn in this simulation.")
                st.rerun()
            else:
                st.warning("No earnings available.")

# =====================================================
# ADMIN DASHBOARD
# =====================================================

elif role == "Admin":

    if selected_page == "Admin Overview":
        hero("MealMint control centre", "Monitor the platform and its financial activity.")

        orders = query("SELECT * FROM orders")
        restaurants = query("SELECT * FROM restaurants")
        tx = query("SELECT * FROM transactions")
        users = query("SELECT * FROM wallets")

        total_revenue = orders["total"].sum() if not orders.empty else 0
        total_orders = len(orders)
        total_restaurants = len(restaurants)
        total_wallets = users["balance"].sum() if not users.empty else 0

        a, b, c, d = st.columns(4)
        with a:
            metric_card("TOTAL ORDERS", str(total_orders))
        with b:
            metric_card("GROSS ORDER VALUE", money(total_revenue))
        with c:
            metric_card("RESTAURANTS", str(total_restaurants))
        with d:
            metric_card("WALLET BALANCES", money(total_wallets))

        st.markdown("### Order status overview")
        if not orders.empty:
            status_counts = orders["status"].value_counts()
            st.bar_chart(status_counts)

        st.markdown("### Platform activity")
        st.write(f"Total recorded transactions: **{len(tx)}**")

    elif selected_page == "All Orders":
        hero("Order management", "View and monitor every platform order.")

        orders = query("SELECT * FROM orders ORDER BY id DESC")

        if orders.empty:
            st.info("No orders recorded yet.")
        else:
            st.dataframe(orders, use_container_width=True, hide_index=True)

            order_id = st.number_input("Order ID to update", min_value=1, step=1)
            status = st.selectbox(
                "New order status",
                ["Confirmed", "Preparing", "Ready for Pickup", "Delivered", "Cancelled"]
            )

            if st.button("Update order status"):
                execute("UPDATE orders SET status=? WHERE id=?", (status, int(order_id)))
                st.success("Order status updated.")
                st.rerun()

    elif selected_page == "Transactions":
        hero("Financial activity", "Monitor simulated wallet and payment transactions.")

        tx = query("SELECT * FROM transactions ORDER BY id DESC")

        if tx.empty:
            st.info("No financial activity recorded yet.")
        else:
            st.dataframe(tx, use_container_width=True, hide_index=True)

            csv = tx.to_csv(index=False).encode("utf-8")
            st.download_button(
                "Download transaction report",
                csv,
                "mealmint_transactions.csv",
                "text/csv"
            )

    elif selected_page == "Platform Data":
        hero("Platform data", "Explore the core data behind MealMint.")

        tab1, tab2, tab3, tab4 = st.tabs([
            "Restaurants", "Menu", "Wallets", "MealMint Flex"
        ])

        with tab1:
            st.dataframe(query("SELECT * FROM restaurants"), use_container_width=True, hide_index=True)

        with tab2:
            st.dataframe(query("SELECT * FROM menu"), use_container_width=True, hide_index=True)

        with tab3:
            st.dataframe(query("SELECT * FROM wallets"), use_container_width=True, hide_index=True)

        with tab4:
            st.dataframe(query("SELECT * FROM flex_records"), use_container_width=True, hide_index=True)

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")
st.markdown(
    "<p style='text-align:center;color:#82928A;font-size:12px;'>"
    "🥑 <b>MealMint</b> — Order Food. Pay Smart. Grow Together."
    "<br>Academic prototype • All payments and financing features are simulated."
    "</p>",
    unsafe_allow_html=True
)
