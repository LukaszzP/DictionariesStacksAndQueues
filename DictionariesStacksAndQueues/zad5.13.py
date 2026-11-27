import queue

stack = queue.LifoQueue()

print("Enter numbers, operators (+, -, *, /), or '=' to calculate:")
while True:
    token = input("> ").strip()

    if token == '=':
        if not stack.empty():
            print("Result:", stack.get())
        break
    elif token in ('+', '-', '*', '/'):
        b = stack.get()
        a = stack.get()
        if token == '+':
            stack.put(a + b)
        elif token == '-':
            stack.put(a - b)
        elif token == '*':
            stack.put(a * b)
        elif token == '/':
            stack.put(a / b)
    else:
        stack.put(float(token))