# Выводит цену акции по названию компании или "Unknown company"
# python3 ./ex02/stock_prices.py Tesla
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
    
    company_input = sys.argv[1]
    
    company_name = company_input.capitalize()
    
    if company_name in COMPANIES:
        ticker = COMPANIES[company_name]
        price = STOCKS[ticker]
        print(price)
    else:
        print("Unknown company")

if __name__ == '__main__':
    main()