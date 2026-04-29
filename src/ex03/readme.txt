Что такое .items()?
.items() — это метод словаря, который возвращает все пары "ключ → значение"
в виде специального объекта, по которому можно итерироваться.

# У нас есть словарь
COMPANIES = {
    'Apple': 'AAPL',
    'Tesla': 'TSLA',
    'Nokia': 'NOK'
}

# .items() возвращает пары (ключ, значение)
print(COMPANIES.items())
# dict_items([('Apple', 'AAPL'), ('Tesla', 'TSLA'), ('Nokia', 'NOK')])


        for company_name, company_ticker in COMPANIES.items():
            if company_ticker == ticker_input:
                print(f"{company_name} {price}")


Внутри цикла библиотека перебирается следующим образом
for ключ, значение in словарь.items():

company_name = ключ
company_ticker = значение