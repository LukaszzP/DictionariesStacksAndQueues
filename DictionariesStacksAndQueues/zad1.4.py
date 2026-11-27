person = {
    "name": "Marek",
    "surname": "Banach",
    "age": 25,
    "hobby": ["swimming", "excursions"],
    "married": True,
    "phone": {"landline": "123444321", "mobile": "777888999"}
}

# 1. Wyświetl imię
print("Name:", person["name"])

# 2. Wyświetl hobby
print("Hobby:", person["hobby"])

# 3. Wyświetl całą zawartość słownika
print("Initial dictionary:", person)

# 4. Zmień nazwisko na 'Nowak'
person["surname"] = "Nowak"

# 5. Zmień stan cywilny
person["married"] = not person["married"]

# 6. Dodaj płeć: 'male'
person["gender"] = "male"

# 7. Dodaj nowe hobby: 'bicycle'
person["hobby"].append("bicycle")

# 8. Dodaj telefon służbowy: '313131444'
person["phone"]["work"] = "313131444"

# 9. Wyświetl całą zawartość słownika iterując po elementach
print("\nUpdated dictionary:")
for key, value in person.items():
    print(f"{key}: {value}")