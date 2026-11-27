import json

def load_reservations(file_name):
    with open(file_name, 'r', encoding='utf-8') as file:
        data = json.load(file)
    return data['reservations'] if isinstance(data, dict) else data

def summarize_reservations(reservations):
    total_rooms = len(reservations)
    paid_count = 0
    unpaid_count = 0
    paid_value = 0.0
    unpaid_value = 0.0

    for res in reservations:
        cost = res['nights'] * res['price_per_night']
        if res['paid']:
            paid_count += 1
            paid_value += cost
        else:
            unpaid_count += 1
            unpaid_value += cost

    return total_rooms, paid_count, unpaid_count, paid_value, unpaid_value

def main():
    reservations = load_reservations('reservations.json')
    total_rooms, paid_count, unpaid_count, paid_value, unpaid_value = summarize_reservations(reservations)

    print(f"Number of rooms: {total_rooms}")
    print(f"Number of paid reservations: {paid_count}")
    print(f"Number of unpaid reservations: {unpaid_count}")
    print(f"Total value of paid reservations: {paid_value:.2f}")
    print(f"Total value of unpaid reservations: {unpaid_value:.2f}")

if __name__ == '__main__':
    main()