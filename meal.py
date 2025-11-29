def main():
    y = input("What time is it? ")
    x = convert(y)
    if x >= 7.0 and x <= 8.0:
        print("breakfast time")
    elif x >= 12.0 and x <= 13.0:
        print("lunch time")
    elif x >= 18.0 and x <= 19.0:
        print("dinner time")
    else:
         return

def convert(time):
    hours, minutes = time.split(":")
    minutes_to_integer = int(minutes)
    minutes_to_hours = minutes_to_integer/60
    minutes_to_float = float(minutes_to_hours)
    rounded_minutes = round(minutes_to_float, 2)
    hours_to_float = float(hours)
    converted_time = float(hours_to_float + rounded_minutes)
    if converted_time > 24.9:
        converted_time = 1.00
    return converted_time

if __name__ == "__main__":
    main()
