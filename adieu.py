import inflect


p = inflect.engine()
names = []

while True:
    try:
        name = input("Name: ")
        names.append(name)

    except EOFError:
        break

formated_list = p.join(names)
print("Adieu, adieu, to", formated_list)
