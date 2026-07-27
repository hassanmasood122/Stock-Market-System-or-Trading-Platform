from data_manager import load_data, save_data
from portfolio import Portfolio
from transaction import Transaction


class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.portfolio = Portfolio()
        self.transactions = []

    def buy_stock(self, stock, quantity):
        self.portfolio.add_stock(stock, quantity)
        self.transactions.append(Transaction(stock, 'buy', quantity, stock.get_price()))
        save_transactions(self)   

    def sell_stock(self, stock, quantity):
        self.portfolio.remove_stock(stock, quantity)
        self.transactions.append(Transaction(stock, 'sell', quantity, stock.get_price()))
        save_transactions(self)   

    def view_portfolio(self, stock_market):
        self.portfolio.display_portfolio(stock_market)

    def view_transactions(self):
        print("----- Transactions -----")
        for t in self.transactions:
            t.display_transaction()


class AdminUser(User):
    def __init__(self, username, password):
        super().__init__(username, password)

    def add_stock(self, stock, stock_market):
        stock_market.add_stock(stock)

    def remove_stock(self, symbol, stock_market):
        stock_market.remove_stock(symbol)


# USER SAVE/LOAD
def save_users(users):
    data = []
    for user in users:
        data.append({
            "username": user.username,
            "password": user.password
        })
    save_data("data/users.json", data)


def load_users():
    data = load_data("data/users.json")
    users = []
    for u in data:
        users.append(User(u['username'], u['password']))
    return users


# TRANSACTION SAVE
def save_transactions(user):
    data = load_data("data/transactions.json")  # load old data first

    for t in user.transactions:
        data.append({
            "username": user.username,
            "symbol": t.stock.symbol,
            "type": t.type,
            "quantity": t.quantity,
            "price": t.price,
            "date": str(t.date)
        })

    save_data("data/transactions.json", data)


# TRANSACTION LOAD (REBUILD PORTFOLIO)
def load_transactions(user, stock_market):
    data = load_data("data/transactions.json")

    for t in data:
        if t["username"] == user.username:
            for stock in stock_market.all_stocks:
                if stock.symbol == t["symbol"]:
                    if t["type"] == "buy":
                        user.portfolio.add_stock(stock, t["quantity"])
                    elif t["type"] == "sell":
                        user.portfolio.remove_stock(stock, t["quantity"])