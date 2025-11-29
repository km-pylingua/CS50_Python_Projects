#make dictionary with every item titlecase
taqueria = {"Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00}

#ignore input that isn't in the dictionary
def main():
    totals = []
    while True:
        try:
            user_input = input("Item: ")
            #user input of item from dictionary (not case sensitive)
            food = user_input.capitalize().title()
            if food in taqueria:
                price = taqueria[food]
                totals.append(price)
                total = sum(totals)
                #display price with $ to 2 decimal points of each item inputted thus far totalled
                print(f"${total:.2f}")
            else:
                continue
        #input control-d to end program
        except EOFError:
            break
main()
