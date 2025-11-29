def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
        if check_letter(s) == True and check_length(s) == True and check_number(s) == True:
            return True

#can be all letters but first two have to be letters
def check_letter(s):
    if s.isalpha() or s[0:2].isalpha():
        return True

#Cannot be less than 2, no more than 6
def check_length(s):
    for char in s:
        if len(s) <= 6 and len(s) >= 2:
            return True
            break
        else:
            break

#numbers cannot be used in the middle of a plate and must come at the end
#first number used cannot be a '0'
def check_number(s):
    #to allow for an all letter plate to pass valid in is_valid function
    if s.isalpha():
        return True
    elif s.isalnum() and s[0:2].isalpha():
        for char in s:
            if char.isdigit():
                first_number = s.index(char)

                if s[first_number:].isdigit() and int(char) != 0:
                    return True

                else:
                    return False
                    break


main()
