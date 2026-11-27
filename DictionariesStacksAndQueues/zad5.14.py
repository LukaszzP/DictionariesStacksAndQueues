import queue

customers = queue.Queue()
ticket_number = 0

while True:
    print("\n1. New customer (take a ticket)")
    print("2. Serve next customer")
    print("0. Quit")
    choice = input("Select an option: ")

    if choice == '1':
        ticket_number += 1
        customers.put(ticket_number)
        print(f"Ticket #{ticket_number} issued and added to the queue.")
    elif choice == '2':
        if not customers.empty():
            served = customers.get()
            print(f"Now serving customer with ticket #{served}.")
        else:
            print("No customers waiting in the queue.")
    elif choice == '0':
        break