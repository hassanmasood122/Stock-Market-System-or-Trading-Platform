# portfolio.py
class Portfolio:
    def __init__(self):
        self.stocks = {}  # symbol → quantity

    def add_stock(self, stock, quantity):
        if stock.symbol in self.stocks:
            self.stocks[stock.symbol] += quantity
        else:
            self.stocks[stock.symbol] = quantity

    def remove_stock(self, stock, quantity):
        if stock.symbol in self.stocks:
            self.stocks[stock.symbol] -= quantity
            if self.stocks[stock.symbol] <= 0:
                del self.stocks[stock.symbol]

    def calculate_total_value(self, stock_market):
        total = 0
        for symbol, qty in self.stocks.items():
            price = stock_market.get_stock_price(symbol)
            if price is not None:
                total += price * qty
        return total

    def display_portfolio(self, stock_market):
        print("----- Portfolio -----")
        for symbol, qty in self.stocks.items():
            price = stock_market.get_stock_price(symbol)
            print(f"{symbol}: {qty} shares @ ${price:.2f} each → Total: ${price*qty:.2f}")
        print(f"Total Portfolio Value: ${self.calculate_total_value(stock_market):.2f}")
        
    