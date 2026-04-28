import sys

def main():
    # Словари из задания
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
    
    # Проверка: должен быть ровно один аргумент
    if len(sys.argv) != 2:
        return
    
    # Получаем строку с выражениями
    input_string = sys.argv[1]
    
    # Разбиваем по запятым
    parts = input_string.split(',')
    
    # Очищаем каждый элемент от пробелов
    cleaned = []
    for item in parts:
        cleaned.append(item.strip())
    
    # Проверка на две запятые подряд (пустые элементы)
    for item in cleaned:
        if item == '':
            return  # ничего не выводим
    
    # Обрабатываем каждый элемент
    for item in cleaned:
        item_upper = item.upper()
        item_capitalized = item.capitalize()
        
        # Проверка: это тикер?
        if item_upper in STOCKS:
            # Ищем компанию по тикеру
            for company, ticker in COMPANIES.items():
                if ticker == item_upper:
                    print(f"{item_upper} is a ticker symbol for {company}")
                    break
        
        # Проверка: это название компании?
        elif item_capitalized in COMPANIES:
            ticker = COMPANIES[item_capitalized]
            price = STOCKS[ticker]
            print(f"{item_capitalized} stock price is {price}")
        
        # Неизвестно
        else:
            print(f"{item} is an unknown company or an unknown ticker symbol")


if __name__ == '__main__':
    main()