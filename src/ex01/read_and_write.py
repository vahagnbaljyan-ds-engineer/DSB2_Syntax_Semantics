# Создаёт файл ds.tsv, где все запятые вне кавычек заменены на табуляции
# python3 ./ex01/read_and_write.py
def replace(line):
    vnutri_kav = False
    result = []
    for char in line:
        if char == '"':
            vnutri_kav = not vnutri_kav
            result.append(char)
        
        elif char == ',' and not vnutri_kav:
            char = "\t"
            result.append(char)
        else:
            result.append(char)

    return ''.join(result)
    
def convert_csv_to_tsv():
    with open('./ex01/ds.csv', 'r') as input_file:
        with open('./ex01/ds.tsv', 'w') as output_file:
            for line in input_file:
                output_file.write(replace(line))

if __name__ == '__main__':
    convert_csv_to_tsv()