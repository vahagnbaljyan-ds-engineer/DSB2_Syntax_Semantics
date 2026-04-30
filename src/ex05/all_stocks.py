# Для каждого выражения в строке выводит:
# для тикера — "TICKER is a ticker symbol for Company",
# для названия компании — "Company stock price is X",
# иначе — "expression is an unknown company or an unknown ticker symbol"
# python3 ./ex05/all_stocks.py 'TSLA , aPPle, Facebook'
import sys

def main():
    COMPANIES = {
        'Apple': 'AAPL',
        'Microsoft': 'MSFT',
        'Netflix': 'NFLX',
        'Tesla': 'TSLA',
        'Nokia': 'NOK'
    }
    
    STOCKS = {
        'AAPL': 287.73,
        'MSFT': 173.79,
        'NFLX': 416.90,
        'TSLA': 724.88,
        'NOK': 3.37
    }
    
    if len(sys.argv) != 2:
        return
    
    input_string = sys.argv[1]
    parts = input_string.split(',')
   
    cleaned = []

    for item in parts:
        cleaned.append(item.strip())
    
    for item in cleaned:
        if item == '':
            return

    for item in cleaned:
        item_upper = item.upper()
        item_capitalized = item.capitalize()
        
        if item_upper in STOCKS:
            for company, ticker in COMPANIES.items():
                if ticker == item_upper:
                    print(f"{item_upper} is a ticker symbol for {company}")
                    break
        elif item_capitalized in COMPANIES:
            ticker = COMPANIES[item_capitalized]
            price = STOCKS[ticker]
            print(f"{item_capitalized} stock price is {price}")
        else:
            print(f"{item} is an unknown company or an unknown ticker symbol")

if __name__ == '__main__':
    main()