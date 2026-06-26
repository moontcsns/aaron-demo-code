def main():
    while True:
        try:
            dollars = dollars_to_float(input("How much was the meal? "))
            percent = percent_to_float(input("What percentage would you like to tip? "))
        except ValueError:
            continue
        tip = dollars * percent
        print(f"Leave ${tip:.2f}")

def dollars_to_float(d):
    return float(d)


def percent_to_float(p):
    if float(p) > 1:

        return float(p) / 100.0
    else:
        return float(p)
A=1

main()