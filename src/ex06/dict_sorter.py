def dict_sorter():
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
    
    # Создаём словарь {страна: число в виде строки}
    country_dict = {}
    for country, number in list_of_tuples:
        country_dict[country] = number
    
    # Создаём список стран для сортировки
    countries_list = list(country_dict.keys())
    
    # Пузырьковая сортировка по УБЫВАНИЮ числа и алфавиту
    n = len(countries_list)
    for i in range(n):
        for j in range(0, n - i - 1):
            country1 = countries_list[j]
            country2 = countries_list[j + 1]
            # Преобразуем строки в числа при сравнении
            value1 = int(country_dict[country1])
            value2 = int(country_dict[country2])
            
            # Определяем, нужно ли менять местами
            swap = False
            
            # Для УБЫВАНИЯ: если первое число МЕНЬШЕ второго, меняем
            # (чтобы большие числа всплывали вперёд)
            if value1 < value2:
                swap = True
            # Если числа равны, сравниваем по алфавиту (от А до Я)
            elif value1 == value2:
                if country1 > country2:  # если первая страна идет позже по алфавиту
                    swap = True
            
            if swap:
                countries_list[j], countries_list[j + 1] = countries_list[j + 1], countries_list[j]
    
    # Выводим ВСЕ страны (не только первые 4)
    for country in countries_list:
        print(country)

if __name__ == '__main__':
    dict_sorter()