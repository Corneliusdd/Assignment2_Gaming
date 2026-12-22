from itertools import count


def avg(total, count):
    try:
        res = total / count
    except ZeroDivisionError:
        print("Cannot calculate an average with zero records")
        return None
    else:
        return res

total = int(input("Total: "))
count = int(input("Count: "))
average = avg(total, count)
print(average)