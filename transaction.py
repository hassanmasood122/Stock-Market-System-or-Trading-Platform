# transaction.py
from datetime import datetime
import pandas as pd

class Transaction:
    def __init__(self, stock, type_, quantity, price):
        self.stock = stock
        self.type = type_  # 'buy' or 'sell'
        self.quantity = quantity
        self.price = price
        self.date = datetime.now()

    def display_transaction(self):
        print(f"{self.date} | {self.type.upper()} | {self.stock.symbol} | Qty: {self.quantity} | Price: ${self.price:.2f}")
        
    

    