def kortej():
    list_of_tuples = [
        ('Russia', '25'),
        ('France', '132'),
        ('Germany', '132'),
        ('Spain', '178'),
        ('Italy', '162'),
        ('Portugal', '17'),
        ('Finland', '3'),
        ('Hungary', '2'),
        ('The Netherlands', '28'),
        ('The USA', '610'),
        ('The United Kingdom', '95'),
        ('China', '83'),
        ('Iran', '76'),
        ('Turkey', '65'),
        ('Belgium', '34'),
        ('Canada', '28'),
        ('Switzerland', '26'),
        ('Brazil', '25'),
        ('Austria', '14'),
        ('Israel', '12')
    ]
    
    # Пустой словарь для результата
    # Ключ = число (строка), значение = список стран
    result = {}
    
    # Перебираем каждый кортеж в списке
    for country, number in list_of_tuples:
        # country = 'Russia', number = '25'
        # country = 'France', number = '132'
        # и так далее...
        
        # Проверяем, есть ли уже такой ключ в словаре
        if number in result:
            # Ключ уже есть → добавляем страну в существующий список
            result[number].append(country)
        else:
            # Ключа нет → создаём новый список с этой страной
            result[number] = [country]
    
    # Теперь выводим результат
    # Перебираем все пары (число, список стран) в словаре
    for number, countries in result.items():
        # number = '25', countries = ['Russia', 'Brazil']
        # number = '132', countries = ['France', 'Germany']
        
        # Для каждой страны в списке печатаем строку
        for country in countries:
            print(f"'{number}' : '{country}'")


if __name__ == '__main__':
    kortej()