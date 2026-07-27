class Stock:
    def __init__(self, symbol, name, price):
        self.symbol = symbol
        self.name = name
        self.price = price

    def get_price(self):
        return self.price


class StockMarket:
    def __init__(self):
        self.all_stocks = []

    def add_stock(self, stock):
        self.all_stocks.append(stock)
        self.save_stocks()

    def remove_stock(self, symbol):
        self.all_stocks = [s for s in self.all_stocks if s.symbol != symbol]
        self.save_stocks()

    def display_all_stocks(self):
        print("----- Available Stocks -----")
        for s in self.all_stocks:
            print(f"{s.symbol} - {s.name} : ${s.price}")

    def get_stock(self, symbol):
        for s in self.all_stocks:
            if s.symbol == symbol:
                return s
        return None

    # JSON persistence
    def save_stocks(self):
        from data_manager import save_data
        data = []
        for s in self.all_stocks:
            data.append({
                "symbol": s.symbol,
                "name": s.name,
                "price": s.price
            })
        save_data("data/stocks.json", data)

    def load_stocks(self):
        from data_manager import load_data
        data = load_data("data/stocks.json")
        self.all_stocks = []
        for s in data:
            self.all_stocks.append(Stock(s['symbol'], s['name'], s['price']))