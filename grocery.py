#input 1 grocery item per line until control D is pressed
def main():
    #dictionary = a collection of {key:value} pairs; key = counted item, value is item
    grocery_list = {}
    while True:
        try:
            #output all items in upper-case
            item = input().upper()
            if item in grocery_list:
                grocery_list[item] += 1
            else:
                grocery_list[item] = 1
        #control D ends program
        except EOFError:
            #sort output alphabetically
            for key in sorted(grocery_list.keys()):
                #prefix each output with the number of times the item was entered
                print(grocery_list[key], key)
            break


main()
