import re

months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

#prompt user for a date in month/day/year or Month Day, Year
#month spelled in string must come from list
#output same date inputed in YYYY-MM-DD format with leading zeros
#assume that every month ahs no more than 31 days, no need to validate whether months has 28,29,30 or 31 days

#hints: use split function in string methods
#hints: list has index method
#hints: format leading zeros with print(f"{n:02}")

while True:
    try:
        date = input("Date: ")
        d = re.split(r'[,,\s]+', date)
        d_2 = list(date.split('/'))
        if "/" in date and d_2[0] not in months:
            year_2 = int(d_2[2])
            month_2 = int(d_2[0])
            day_2 = int(d_2[1])
            if month_2<=12 and day_2<=31:
                output = f"{year_2:04}-{month_2:02}-{day_2:02}"
                print(output)
                break
            else:
                continue

        elif d[0] in months and ',' in date:
            year_1 = d[2]
            day_1 = int(d[1])
            month_1 = d[0]
            index = str(months.index(month_1)+1)
            index_int = int(index)
            if index_int<=12 and day_1<=31:
                output = f"{year_1:04}-{index_int:02}-{day_1:02}"
                print(output)
                break
            else:
                continue

        else:
            continue

    except ValueError:
        break
    except EOFError:
        break






