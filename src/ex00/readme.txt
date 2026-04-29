def data_types():
    my_int = 10
    my_str = "hello"
    my_float = 5.5
    my_bool = False
    my_list = ["apple", "banana", "cherry"]
    my_dict = {"name": "Bob", "age": 30}
    my_tuple = (3, 4)
    my_set = {5, 6}
    
    Создаем пустой список
    my_list = []
    Добавляем в конец спсика новый элемент
    my_list.append(type(my_int).__name__)
    my_list.append(type(my_str).__name__)
    my_list.append(type(my_float).__name__)
    my_list.append(type(my_bool).__name__)
    my_list.append(type(my_list).__name__)
    my_list.append(type(my_dict).__name__)
    my_list.append(type(my_tuple).__name__)
    my_list.append(type(my_set).__name__)
    
    Берёт список и соединяет его элементы в одну строку, вставляя между ними ", "
    result = ", ".join(my_list)

    Когда ставим f будет печататся все внутри " " как текст то, что внутри { } как переменная
    print(f"[{result}]")

Этот код определяет, запущен ли файл как программа или импортирован как библиотека
if __name__ == '__main__':
    data_types()