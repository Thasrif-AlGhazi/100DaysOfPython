def main():
    bill = dollars_to_float(input("How much for Meal?"))
    tip_p = percent_to_float(input("What is the Percentage for Tip?"))
    tip = bill * tip_p
    print(f"Leave ${tip:.2f}")

def dollars_to_float(d):
    return float(d.strip("$"))

def percent_to_float(p):
    return float(p.strip("%"))/100

main()



