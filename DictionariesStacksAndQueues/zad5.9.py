import csv

provinces = {}
vehicle_counts = {}

with open('province.csv', 'r', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    for row in reader:
        letter = row['Letter']
        name = row['Name']
        provinces[letter] = name
        vehicle_counts[name] = 0

with open('vehicle.txt', 'r', encoding='utf-8') as file:
    for line in file:
        plate = line.strip()
        if plate:
            first_letter = plate[0].upper()
            if first_letter in provinces:
                province_name = provinces[first_letter]
                vehicle_counts[province_name] += 1

for province, count in vehicle_counts.items():
    print(f"{province}: {count}")