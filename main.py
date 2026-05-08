import yfinance as yf 

user_balance = 100000
user_stocks = []
user_stocks_prices = []

def retrieve_tickers():
    with open('all_tickers.txt', 'r') as file:
        data = file.read()
    return data.split(',')

def is_num(num):
    for x in num:   
        if x not in "1234567890":
            return False
    return True

def total_equity_calc(user_balance,user_stocks):
    total_equity = 0
    for x in range(len(user_stocks)):
        total_equity += float((yf.Ticker(user_stocks[x]).info['currentPrice'])) 
    return total_equity + user_balance

def intro():
    input("\nWelcome to my AP CSP Create Project! [Enter] to continue...")
    input("\nIn this project, I create a fully accurate stock trading simulator. [Enter] to continue...")
    input("\nYou start out with $100,000 and get to buy and sell as many stocks as you like [Enter] to continue...")
    input("\nWith this you are also able to exit the program and come back whenever you want to check in on your portfolio and everything is saved in a file called 'user_data.txt'! [Enter] to continue...")
    input("\nKeep in mind that since this simulator follows the market live the stock prices will not change in closed hours. [Enter] to continue...")
    input("Also keep in mind that you may need to search up the 'ticker' for a stock you are interested in buying/selling if you don't know it! A ticker is basically the ID or name for a stock that is given to it when it goes public on the stock market.")
    home(user_balance, user_stocks, user_stocks_prices)

def home(user_balance,user_stocks,user_stocks_prices):
    with open('user_data.txt', 'w') as file:
        file.write(','.join(user_stocks) + '\n')
        file.write(','.join([str(price) for price in user_stocks_prices]) + '\n')
        file.write(str(user_balance))
    pandl = []
    print("\n\n\n\n\nMy Portfolio:")
    print("------------------------------------------------------------------------------------")
    for x in range(len(user_stocks)):
        y = f"{(yf.Ticker(user_stocks[x]).info['currentPrice']-float(user_stocks_prices[x])):.2f}"
        z = f"{yf.Ticker(user_stocks[x]).info['currentPrice']:.2f}"
        t = f"{user_stocks_prices[x]}"
        r = f"{user_stocks[x]}"
        print(f"| ID: {x} | One share of ${r} | Price Bought At: ${t} | Current Price: ${z} | P/L: ${y} |") 
        pandl.append(float((yf.Ticker(user_stocks[x]).info['currentPrice'])-(float(user_stocks_prices[x])))) 
    print("------------------------------------------------------------------------------------")
    print(f"| Account balance: ${float(user_balance):.2f} | Total Equity: ${total_equity_calc(user_balance,user_stocks):.2f} | Total P/L: ${(sum(pandl)):.2f} | ")
    print("------------------------------------------------------------------------------------")
    home_choice = input("\n\n\n\n\nEnter [1] if you would like to buy a stock, [2] if you would like to sell a stock, [3] to reload stock data, or [4] to completely reset and end your game\n\n>>> ")
    action(home_choice, user_balance)

def action(home_choice,user_balance):
    if home_choice == "1":   
        ticker1 = input("\nEnter the ticker of the stock you would like to buy\n\n>>> ")
        if ticker1 not in retrieve_tickers():
            input("\n\nYou entered an invalid ticker! [Enter] to go back...")
            home(user_balance,user_stocks,user_stocks_prices)
        quantity1 = input("Enter the quantity of the stock you would like to buy (keep balance in mind)\n\n>>> ")
        x = f"{(int(quantity1)*float(yf.Ticker(ticker1).info['currentPrice'])):.2f}"
        if is_num(quantity1) != True:
            input("Make sure to input a number when putting in a quantity! [Enter] to go back...")
            home(user_balance,user_stocks,user_stocks_prices)
        if not float(quantity1)*float(yf.Ticker(ticker1).info['currentPrice']) <= user_balance: 
            print(f"\n\nYour balance: ${user_balance:.2f}, the cost of stock you requested: ${x}") 
            input("You do not have enough money to buy this quantity of stock! [Enter] to go back...")
            home(user_balance,user_stocks,user_stocks_prices)
        for x in range(int(quantity1)):
            user_stocks.append(ticker1)
            user_stocks_prices.append(float(yf.Ticker(ticker1).info['currentPrice'])) 
            user_balance -= float(yf.Ticker(ticker1).info['currentPrice']) 
        home(user_balance,user_stocks,user_stocks_prices)
    elif home_choice == "2":
        id = input("\nEnter the ID(s) of the stock(s) you would like to sell in a comma separated list ex: [0,1,2] or [0]\n\n>>> ")
        new_id = id.split(",")
        if not all(is_num(i.strip()) for i in new_id):
            input("Make sure to input just numbers or comma seperated numbers when putting in IDs! [Enter] to go back...")
            home(user_balance, user_stocks, user_stocks_prices)
        ids_to_sell = sorted([int(i.strip()) for i in new_id], reverse=True)
        for idx in ids_to_sell:
            if idx < len(user_stocks):
                user_balance += float(yf.Ticker(user_stocks[idx]).info['currentPrice'])
                user_stocks.pop(idx)
                user_stocks_prices.pop(idx)
            else:
                input(f"Invalid ID {idx}. [Enter] to go back...")
                home(user_balance, user_stocks, user_stocks_prices)
        home(user_balance, user_stocks, user_stocks_prices)
    elif home_choice == "3":
        home(user_balance,user_stocks,user_stocks_prices)
    elif home_choice == "4":
        end_game = input("Are you sure you would like to reset and end the game? input [1] to erase data or [2] to go back\n\n>>> ")
        if end_game == "1":
            with open('user_data.txt', 'w'):
                pass
        else:
            home(user_balance,user_stocks,user_stocks_prices)
    else:
        input("Invalid input. [Enter] to go back...")
        home(user_balance,user_stocks,user_stocks_prices)

try:
    with open('user_data.txt', 'r') as file:
        lines = file.readlines()
        if len(lines) >= 3:
            user_stocks = lines[0].strip().split(',') if lines[0].strip() else []
            user_stocks_prices = list(map(float, lines[1].strip().split(','))) if lines[1].strip() else []
            user_balance = float(lines[2].strip())
            home(user_balance, user_stocks, user_stocks_prices)
        else:
            intro()  
except FileNotFoundError:
    intro()