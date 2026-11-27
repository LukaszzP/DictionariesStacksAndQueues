import queue

number = int(input("Natural number: "))
stack = queue.LifoQueue()

if number == 0:
    stack.put(0)
else:
    n = number
    while n > 0:
        stack.put(n % 2)
        n //= 2

binary = ""
while not stack.empty():
    binary += str(stack.get())

print(f"Binary number: {binary}")