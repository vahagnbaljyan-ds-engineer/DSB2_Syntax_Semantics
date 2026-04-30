# Создаёт файл employees.tsv и выводит персональное приветствие для указанного email
# python3 ./ex08/names_extractor.py ./ex08/employees.txt
import sys
def main():
    if len(sys.argv) != 2:
        return

    email_file = sys.argv[1]
    with open(email_file, 'r') as f1:
        with open('./ex08/employees.tsv', 'w') as f2:
            f2.write("Name\tSurname\tEmail\n")
            for line in f1:
                email_body = line.strip().split('@')[0]
                employee_name = email_body.split('.')[0]
                employee_surname = email_body.split('.')[1]

                name = employee_name.capitalize()
                surname = employee_surname.capitalize()
                email = line.strip()
                f2.write(f"{name}\t{surname}\t{email}\n")
    
if __name__ == '__main__':
    main()