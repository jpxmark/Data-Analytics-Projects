# CALCULATOR PROJECT v3

def addition(first_num, second_num):
    return first_num + second_num

def subtraction(first_num, second_num):
    return first_num - second_num

def multiplication(first_num, second_num):
    return first_num * second_num

def division(first_num, second_num):
    if second_num == 0:
        return("Cannot divide by 0.")
    return first_num / second_num

quit_answer = ""

# Ask for first/second numbers and operator
while quit_answer != "q":
    first_num = float(input("First number: "))
    operator = input("Operator: ")
    second_num = float(input("Second number: "))
    if operator == "+":
        result = addition(first_num, second_num)
    elif operator == "-":
        result = subtraction(first_num, second_num)
    elif operator == "*":
        result = multiplication(first_num, second_num)
    elif operator == "/":
        result = division(first_num, second_num)
    else: 
        result = "Invalid (not an operator)."
    print("Your answer is " + str(result))

    quit_answer = input("Type q to quit, or press Enter to keep going: ")


# Calculator Project v3 changelog:

# - Each operator is its own def function
# - Dividing by 0 gives an error