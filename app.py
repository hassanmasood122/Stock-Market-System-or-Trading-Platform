# =========================================
# app.py
# Professional Stock Market Dashboard
# =========================================

import streamlit as st
import json
import os
from datetime import datetime
import pandas as pd
import yfinance as yf

# =========================================
# PAGE CONFIG
# =========================================

st.set_page_config(
    page_title="Stock Market Dashboard",
    page_icon="📈",
    layout="wide"
)

# =========================================
# CUSTOM CSS
# =========================================

st.markdown("""
<style>

.main {
    background-color: #0e1117;
    color: white;
}

h1, h2, h3 {
    color: #00ff99;
}

.stButton > button {
    background-color: #00c853;
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 100%;
    font-size: 16px;
}

.stTextInput > div > div > input {
    border-radius: 10px;
}

.stNumberInput > div > div > input {
    border-radius: 10px;
}

section[data-testid="stSidebar"] {
    background-color: #111827;
}

</style>
""", unsafe_allow_html=True)

# =========================================
# BASE DIRECTORY
# =========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# =========================================
# LOAD DATA
# =========================================

def load_data(file):

    filepath = os.path.join(BASE_DIR, file)

    if not os.path.exists(filepath):
        return []

    with open(filepath, "r") as f:
        return json.load(f)

# =========================================
# SAVE DATA
# =========================================

def save_data(file, data):

    filepath = os.path.join(BASE_DIR, file)

    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    with open(filepath, "w") as f:
        json.dump(data, f, indent=4)

# =========================================
# DATABASE
# =========================================

users = load_data("data/users.json")
transactions = load_data("data/transactions.json")

# =========================================
# STOCK LIST
# =========================================

stocks = [
    {"symbol": "AAPL", "name": "Apple"},
    {"symbol": "TSLA", "name": "Tesla"},
    {"symbol": "GOOGL", "name": "Google"},
    {"symbol": "MSFT", "name": "Microsoft"},
    {"symbol": "AMZN", "name": "Amazon"}
]

# =========================================
# LIVE STOCK PRICE
# =========================================

def get_live_price(symbol):

    try:

        stock = yf.Ticker(symbol)

        data = stock.history(period="1d")

        if not data.empty:
            return round(data["Close"].iloc[-1], 2)

        return 0

    except:
        return 0

# =========================================
# SESSION
# =========================================

if "user" not in st.session_state:
    st.session_state.user = None

# =========================================
# TITLE
# =========================================

st.title("📈 Professional Stock Market Dashboard")

# =========================================
# LOGIN / REGISTER
# =========================================

if st.session_state.user is None:

    tab1, tab2 = st.tabs(["🔐 Login", "📝 Register"])

    # =====================================
    # LOGIN
    # =====================================

    with tab1:

        st.subheader("User Login")

        username = st.text_input("Username")

        password = st.text_input(
            "Password",
            type="password"
        )

        if st.button("Login"):

            found = False

            for u in users:

                if u["username"] == username and u["password"] == password:

                    st.session_state.user = username

                    found = True

                    st.success("Login Successful!")

                    st.rerun()

            if not found:
                st.error("Invalid Username or Password")

    # =====================================
    # REGISTER
    # =====================================

    with tab2:

        st.subheader("Create Account")

        new_user = st.text_input("New Username")

        new_pass = st.text_input(
            "New Password",
            type="password"
        )

        if st.button("Register"):

            users.append({
                "username": new_user,
                "password": new_pass
            })

            save_data("data/users.json", users)

            st.success("Account Created Successfully!")

# =========================================
# MAIN DASHBOARD
# =========================================

else:

    # =====================================
    # SIDEBAR
    # =====================================

    st.sidebar.title(f"👤 {st.session_state.user}")

    menu = st.sidebar.radio(
        "Navigation",
        [
            "🏠 Dashboard",
            "📊 Live Market",
            "💰 Buy Stock",
            "📉 Sell Stock",
            "💼 Portfolio",
            "📜 Transactions",
            "🚪 Logout"
        ]
    )

    # =====================================
    # DASHBOARD
    # =====================================

    if menu == "🏠 Dashboard":

        st.subheader("📊 Market Overview")

        col1, col2, col3 = st.columns(3)

        total_transactions = len(transactions)

        total_buy = len([
            t for t in transactions
            if t["type"] == "buy"
        ])

        total_sell = len([
            t for t in transactions
            if t["type"] == "sell"
        ])

        col1.metric(
            "Total Transactions",
            total_transactions
        )

        col2.metric(
            "Buy Orders",
            total_buy
        )

        col3.metric(
            "Sell Orders",
            total_sell
        )

        st.write("## 📈 Live Stock Prices")

        market_data = []

        for stock in stocks:

            live_price = get_live_price(stock["symbol"])

            market_data.append({
                "Symbol": stock["symbol"],
                "Company": stock["name"],
                "Live Price ($)": live_price
            })

        st.dataframe(market_data)

    # =====================================
    # LIVE MARKET
    # =====================================

    elif menu == "📊 Live Market":

        st.subheader("📈 Live Stock Market")

        symbols = [s["symbol"] for s in stocks]

        selected_stock = st.selectbox(
            "Select Stock",
            symbols
        )

        live_price = get_live_price(selected_stock)

        st.metric(
            label=f"{selected_stock} Live Price",
            value=f"${live_price}"
        )

        st.write("## 📊 Stock Price Chart")

        stock_data = yf.Ticker(selected_stock)

        history = stock_data.history(period="1mo")

        st.line_chart(history["Close"])

    # =====================================
    # BUY STOCK
    # =====================================

    elif menu == "💰 Buy Stock":

        st.subheader("💰 Buy Shares")

        symbols = [s["symbol"] for s in stocks]

        selected_stock = st.selectbox(
            "Choose Stock",
            symbols
        )

        quantity = st.number_input(
            "Quantity",
            min_value=1,
            step=1
        )

        live_price = get_live_price(selected_stock)

        st.info(f"Current Price: ${live_price}")

        if st.button("Buy Stock"):

            transactions.append({

                "username": st.session_state.user,

                "symbol": selected_stock,

                "type": "buy",

                "quantity": quantity,

                "price": live_price,

                "date": str(datetime.now())

            })

            save_data(
                "data/transactions.json",
                transactions
            )

            st.success(
                f"Bought {quantity} shares of {selected_stock}"
            )

    # =====================================
    # SELL STOCK
    # =====================================

    elif menu == "📉 Sell Stock":

        st.subheader("📉 Sell Shares")

        symbols = [s["symbol"] for s in stocks]

        selected_stock = st.selectbox(
            "Choose Stock",
            symbols
        )

        quantity = st.number_input(
            "Quantity ",
            min_value=1,
            step=1
        )

        live_price = get_live_price(selected_stock)

        st.info(f"Current Price: ${live_price}")

        if st.button("Sell Stock"):

            transactions.append({

                "username": st.session_state.user,

                "symbol": selected_stock,

                "type": "sell",

                "quantity": quantity,

                "price": live_price,

                "date": str(datetime.now())

            })

            save_data(
                "data/transactions.json",
                transactions
            )

            st.success(
                f"Sold {quantity} shares of {selected_stock}"
            )

    # =====================================
    # PORTFOLIO
    # =====================================

    elif menu == "💼 Portfolio":

        st.subheader("💼 Your Portfolio")

        portfolio = {}

        for t in transactions:

            if t["username"] == st.session_state.user:

                symbol = t["symbol"]

                qty = t["quantity"]

                if symbol not in portfolio:
                    portfolio[symbol] = 0

                if t["type"] == "buy":
                    portfolio[symbol] += qty

                else:
                    portfolio[symbol] -= qty

        portfolio_data = []

        total_value = 0

        for symbol, qty in portfolio.items():

            if qty > 0:

                live_price = get_live_price(symbol)

                total = live_price * qty

                total_value += total

                portfolio_data.append({

                    "Stock": symbol,

                    "Shares": qty,

                    "Live Price": live_price,

                    "Total Value": round(total, 2)

                })

        if portfolio_data:

            df = pd.DataFrame(portfolio_data)

            st.dataframe(df)

            st.write(
                f"## 💰 Total Portfolio Value: ${round(total_value, 2)}"
            )

            st.write("## 📊 Portfolio Distribution")

            chart_df = df.set_index("Stock")

            st.bar_chart(chart_df["Total Value"])

        else:

            st.warning("No Stocks in Portfolio")

    # =====================================
    # TRANSACTIONS
    # =====================================

    elif menu == "📜 Transactions":

        st.subheader("📜 Transaction History")

        user_transactions = [

            t for t in transactions

            if t["username"] == st.session_state.user

        ]

        if user_transactions:

            df = pd.DataFrame(user_transactions)

            st.dataframe(df)

            st.write("## 📊 Buy vs Sell Analysis")

            chart_data = df["type"].value_counts()

            st.bar_chart(chart_data)

        else:

            st.warning("No Transactions Found")

    # =====================================
    # LOGOUT
    # =====================================

    elif menu == "🚪 Logout":

        st.session_state.user = None

        st.success("Logged Out Successfully!")

        st.rerun()