import queue

stack = queue.LifoQueue()

# 1–7. Umieszczanie liczb na stosie
for number in [2, 3, 7, 4, 1, 9, 8]:
    stack.put(number)

# 8. Suma dwóch ostatnich liczb (8 + 9 = 17)
last_two_sum = stack.get() + stack.get()
print("Sum of the last two numbers:", last_two_sum)

# 9. Suma pozostałych elementów za pomocą pętli while (1 + 4 + 7 + 3 + 2 = 17)
remaining_sum = 0
while not stack.empty():
    remaining_sum += stack.get()

print("Sum of remaining stack elements:", remaining_sum)