def main():
    a = input("Expression: ")
    x, y, z = a.split(" ")
    value_1 = int(x)
    value_2 = int(z)
    if y == "+":
        add_answer = addition(value_1, value_2)
        print(add_answer)
    elif y == "-":
        sub_answer = subtraction(value_1, value_2)
        print(sub_answer)
    elif y == "*":
        mult_answer = multiplication(value_1, value_2)
        print(mult_answer)
    elif y == "/":
        div_answer = division(value_1, value_2)
        print(div_answer)
    else:
        print("Please enter a mathematical function: +, /, *, or -")

def addition(addition_1, addition_2):
    floated_answer = float((addition_1)+(addition_2))
    answer_to_addition_function = round(floated_answer, 2)
    return answer_to_addition_function

def subtraction(subtraction_1, subtraction_2):
    floated_answer = float((subtraction_1)-(subtraction_2))
    answer_to_subtraction_function = round(floated_answer, 2)
    return answer_to_subtraction_function

def multiplication(multiply_1, multiply_2):
    floated_answer = float((multiply_1)*(multiply_2))
    answer_to_multiplication_function = round(floated_answer, 2)
    return answer_to_multiplication_function

def division(divide_1, divide_2):
    floated_answer = float((divide_1)/(divide_2))
    answer_to_division_function = round(floated_answer, 2)
    return answer_to_division_function

main()

