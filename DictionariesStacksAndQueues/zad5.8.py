prices = {'milk': 1.49, 'butter': 2.09, 'juice': 1.19, 'bread': 1.99}
cart = {'juice': 3, 'bread': 1, 'milk': 2}

total_cost = sum(prices[item] * quantity for item, quantity in cart.items())
print(f"Total cost: {total_cost:.2f}")