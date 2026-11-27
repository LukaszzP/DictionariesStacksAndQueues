countries = [
    {"name": "Poland", "population": 38000000},
    {"name": "Germany", "population": 83200000},
    {"name": "France", "population": 67800000},
    {"name": "Spain", "population": 47400000},
    {"name": "Italy", "population": 58900000}
]

print(f"{'COUNTRY':<10} {'POPULATION'}")
for country in countries:
    print(f"{country['name']:<10} {country['population']}")