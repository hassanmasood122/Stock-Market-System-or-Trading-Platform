from users import User, load_users, save_users, load_transactions
from stocks import StockMarket, Stock

# Initialize Market and Users

market = StockMarket()
market.load_stocks()  # Load stocks from JSON if any

# Add default stocks if none exist
if not market.all_stocks:
    market.add_stock(Stock("AAPL", "Apple Inc.", 150))
    market.add_stock(Stock("GOOGL", "Alphabet Inc.", 2800))
    market.add_stock(Stock("TSLA", "Tesla Inc.", 700))

users = load_users()


# Functions

def register():
    username = input("Enter username: ")
    password = input("Enter password: ")
    user = User(username, password)
    users.append(user)
    save_users(users)
    print("User registered successfully!")

def login():
    username = input("Enter username: ")
    password = input("Enter password: ")
    for user in users:
        if user.username == username and user.password == password:
            print("Login successful!")
            return user
    print("Invalid credentials!")
    return None


# Main Program Loop

while True:
    print("\n1. Register\n2. Login\n3. Exit")
    choice = input("Choose: ")

    if choice == "1":
        register()

    elif choice == "2":
        current_user = login()
        if current_user:
            # Rebuild portfolio from transactions
            load_transactions(current_user, market)

            while True:
                print("\n1. View Stocks\n2. Buy\n3. Sell\n4. Portfolio\n5. Transactions\n6. Logout")
                ch = input("Choose: ")

                if ch == "1":
                    market.display_all_stocks()

                elif ch == "2":
                    symbol = input("Enter stock symbol: ").upper()
                    qty = int(input("Enter quantity: "))
                    stock = market.get_stock(symbol)
                    if stock:
                        current_user.buy_stock(stock, qty)
                        print(f"Bought {qty} shares of {symbol}")
                    else:
                        print("Stock not found!")

                elif ch == "3":
                    symbol = input("Enter stock symbol: ").upper()
                    qty = int(input("Enter quantity: "))
                    stock = market.get_stock(symbol)
                    if stock:
                        current_user.sell_stock(stock, qty)
                        print(f"Sold {qty} shares of {symbol}")
                    else:
                        print("Stock not found!")

                elif ch == "4":
                    current_user.view_portfolio(market)

                elif ch == "5":
                    current_user.view_transactions()

                elif ch == "6":
                    save_users(users)
                    print("Logged out!")
                    break

                else:
                    print("Invalid choice!")

    elif choice == "3":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")
        