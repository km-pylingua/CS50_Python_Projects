import random

people = ["Rahul", "Kristi", "Ryan"]

def main():
    random.seed(0)
    print(random.choices(people, k=2))

main()
