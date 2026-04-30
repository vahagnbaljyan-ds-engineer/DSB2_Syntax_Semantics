# Выводит список из 8 имён типов данных
# python3 ./ex00/data_types.py
def data_types():
    my_int = 10
    my_str = "hello"
    my_float = 5.5
    my_bool = False
    my_list = ["apple", "banana", "cherry"]
    my_dict = {"name": "Bob", "age": 30}
    my_tuple = (3, 4)
    my_set = {5, 6}
    
    my_list = []
    my_list.append(type(my_int).__name__)
    my_list.append(type(my_str).__name__)
    my_list.append(type(my_float).__name__)
    my_list.append(type(my_bool).__name__)
    my_list.append(type(my_list).__name__)
    my_list.append(type(my_dict).__name__)
    my_list.append(type(my_tuple).__name__)
    my_list.append(type(my_set).__name__)
    
    result = ", ".join(my_list)
    print(f"[{result}]")

if __name__ == '__main__':
    data_types()