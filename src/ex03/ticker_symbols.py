# Выводит название компании и цену по тикеру или "Unknown ticker"
# python3 ./ex03/ticker_symbols.py TSLA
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
    
    ticker_input = sys.argv[1]
    ticker_input = ticker_input.upper()
    
    if ticker_input in STOCKS:
        price = STOCKS[ticker_input]
        for company_name, company_ticker in COMPANIES.items():
            if company_ticker == ticker_input:
                print(f"{company_name} {price}")
    else:
        print("Unknown ticker")

if __name__ == '__main__':
    main()