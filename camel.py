def main():
    camel_case = input("camelCase: ")
    print("snake_case: ", end="")
    return snake(camel_case)

def snake(x):
    x = str(x)
    for char in x:
        if char.isupper()==True:
            char = char.lower()
            print("_" + char, end="")
        else:
            print(char, end="")

main()
