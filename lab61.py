def sequential_calculator():
    result = None
    operand = None
    operator = None
    wait_for_number = True  

    while True:
        user_input = input(">>> ").strip()
        if user_input == '=':
            if result is not None:
                print(f"Result: {float(result)}")
            else:
                print("Result: 0.0")
            break

        if wait_for_number:
            try:
                operand = float(user_input)
                
                if result is None:
                    result = operand
                else:
                    if operator == '+':
                        result += operand
                    elif operator == '-':
                        result -= operand
                    elif operator == '*':
                        result *= operand
                    elif operator == '/':
                        if operand == 0:
                            print("Помилка: ділення на нуль!")
                            continue
                        result /= operand

                wait_for_number = False

            except ValueError:
                print(f"'{user_input}'")
        else:
            if user_input in ('+', '-', '*', '/'):
                operator = user_input
                wait_for_number = True
            else:
                print(f"{user_input} не '+' або '-' або '/' або '*'")

sequential_calculator()