#user inputs some fraction x/y where X and Y is an integer
def main():
    while True:
        try:
            user_input = input("Fraction: ")
            user_input_list = user_input.split('/')
            x = int(user_input_list[0])
            y = int(user_input_list[1])
            fuel_percentage = percentage(x, y)
            #If >=1%, return
            if x > y:
                pass
            elif fuel_percentage <=1:
                print("E")
                break
            #If 99%=<, return F
            elif fuel_percentage <= 100 and fuel_percentage >= 99:
                print("F")
                break
            elif fuel_percentage > 100:
                pass
            else:
                #If X or Y is not an integer, reprompt user
                print(f"{fuel_percentage}%")
                break

        #Handle ValueError & ZeroDivisionError
        except ValueError:
            pass
        except ZeroDivisionError:
            pass

#X/Y returns a percentage rounded to the nearest integer
def percentage(numerator, denomenator):
    percent = round((numerator/ denomenator) * 100)
    return percent


main()
