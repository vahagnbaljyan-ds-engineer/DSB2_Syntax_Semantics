# Выводит список email-адресов в зависимости от аргумента
# -call_center (клиенты без письма)
# -potential_clients (участники не клиенты)
# -loyalty_program (клиенты не участники)
# python3 ./ex07/marketing.py call_center
# python3 ./ex07/marketing.py potential_clients
# python3 ./ex07/marketing.py loyalty_program
import sys
def main():
    # адреса клиентов
    clients = ['andrew@gmail.com', 'jessica@gmail.com', 'ted@mosby.com',
    'john@snow.is', 'bill_gates@live.com', 'mark@facebook.com',
    'elon@paypal.com', 'jessica@gmail.com']
    # адреса участников последнего мероприятия
    participants = ['walter@heisenberg.com', 'vasily@mail.ru',
    'pinkman@yo.org', 'jessica@gmail.com', 'elon@paypal.com',
    'pinkman@yo.org', 'mr@robot.gov', 'eleven@yahoo.com']
    # адреса клиентов, которые просмотрели последнее рекламное письмо
    recipients = ['andrew@gmail.com', 'jessica@gmail.com', 'john@snow.is']

    clients_set = set(clients)
    participants_set = set(participants)
    recipients_set = set(recipients)

    call_center =  clients_set - recipients_set
    potential_clients = participants_set - clients_set
    loyalty_program = clients_set - participants_set
    
    if len(sys.argv) != 2:
        return

    task = sys.argv[1]
    if task not in ['call_center', 'potential_clients', 'loyalty_program']:
        raise ValueError("Wrong task name")
    
    for_print = []
    if task == "call_center": 
        for_print = list(call_center)
    elif task == "potential_clients": 
        for_print = list(potential_clients)
    else: 
        for_print = list(loyalty_program)
    print(for_print)
    
if __name__ == '__main__':
    main()