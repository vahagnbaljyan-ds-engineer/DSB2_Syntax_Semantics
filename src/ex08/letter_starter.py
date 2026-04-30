# Создаёт файл employees.tsv и выводит персональное приветствие для указанного email
# python3 ./ex08/letter_starter.py bradley.barcola@corp.com
import sys

def main():
    if len(sys.argv) != 2:
        return
    
    search_email = sys.argv[1]
    name = False
    
    with open('./ex08/employees.tsv', 'r') as f:
        next(f)
        
        for line in f:
            parts = line.strip().split('\t')
            if parts[2] == search_email:
                name = parts[0]
                break
    
    if name:
        print(f"{name}, Welcome to our team! We're sure it will be a pleasure playing with you. It's important to us to become the number one team in Europe. We're ready to receive this prestigious award for the second year in a row..")

if __name__ == '__main__':
    main()