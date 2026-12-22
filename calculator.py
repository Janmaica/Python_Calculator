
def calculate(first_number, second_number, operator):
    match operator:
        case "+":
            return first_number + second_number
        case "-":
            return first_number - second_number
        case "*":
            return first_number * second_number
        case "/":
            if second_number == 0:
                raise ZeroDivisionError("Cannot divide by Zero")
            
            return first_number / second_number