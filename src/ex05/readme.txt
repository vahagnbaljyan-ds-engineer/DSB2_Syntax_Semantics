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
    
    # Проверяем количество аргументов . Должно быть не меньше и не больше 2
    if len(sys.argv) != 2:
        return
    
    # в переменную записыаем полученную строку
    input_string = sys.argv[1]
    # компоненты строк разделены запятыми, разбиваем на части и записываем в part (тип переменного list)
    parts = input_string.split(',')

    # создаем пустой список    
    cleaned = []

    # записываем в cleaned компоненты part предварительно удаляя пробелы спереди и сзади
    for item in parts:
        cleaned.append(item.strip())
    
# если в cleaned есть пустые компоненты завершить выполнение скрипта
    for item in cleaned:
        if item == '':
            return

    for item in cleaned:
        # превращаем все буквы компонентов в заглавные в переменной item_upper
        item_upper = item.upper()
        # превращаем только первую букву заглавным в переменной item_capitalized
        item_capitalized = item.capitalize()
        
        # если аргумент тикер и в библиотеке STOCKS есть переменная item_upper попадаем в цикл
        if item_upper in STOCKS:
            # ищем компании по тикеру и печатаем тикер + название компании
            for company, ticker in COMPANIES.items():
                if ticker == item_upper:
                    print(f"{item_upper} is a ticker symbol for {company}")
                    break
        # если аргумент название компании печатаем название компании + цену акции
        elif item_capitalized in COMPANIES:
            ticker = COMPANIES[item_capitalized]
            price = STOCKS[ticker]
            print(f"{item_capitalized} stock price is {price}")
        else:
        # в противном случае пишем что это неизвестная компания
            print(f"{item} is an unknown company or an unknown ticker symbol")

if __name__ == '__main__':
    main()