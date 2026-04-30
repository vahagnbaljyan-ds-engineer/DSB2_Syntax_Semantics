import sys
def main():
    clients = ['andrew@gmail.com', 'jessica@gmail.com', 'ted@mosby.com',
    'john@snow.is', 'bill_gates@live.com', 'mark@facebook.com',
    'elon@paypal.com', 'jessica@gmail.com']
    participants = ['walter@heisenberg.com', 'vasily@mail.ru',
    'pinkman@yo.org', 'jessica@gmail.com', 'elon@paypal.com',
    'pinkman@yo.org', 'mr@robot.gov', 'eleven@yahoo.com']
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