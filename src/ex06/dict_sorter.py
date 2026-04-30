# Выводит названия стран в порядке убывания числа, при равенстве — по алфавиту
# python3 ./ex06/dict_sorter.py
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
    
    country_dict = {}
    for country, number in list_of_tuples:
        country_dict[country] = int(number)
    
    def get_sort_key(country):
        number = country_dict[country]
        return (-number, country)

    sorted_countries = sorted(country_dict.keys(), key=get_sort_key)
    
    for country in sorted_countries:
        print(country)

if __name__ == '__main__':
    dict_sorter()