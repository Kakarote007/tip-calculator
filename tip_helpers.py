# tip_helpers.py
import math

def calculate_tip(bill, tip_pct):
    return bill * (tip_pct / 100)

def calculate_total(bill, tip_amount):
    return bill + tip_amount

def calculate_per_person(total, people):
    return math.ceil(total / people)

def tip_message(tip_pct):
    if tip_pct >= 20:
        return "Generous tipper!"
    elif tip_pct >= 15:
        return "Standard tip."
    else:
        return "Consider tipping a bit more."
    

def format_receipt(restaurant, total, tip_pct):
    receipt = f"\n------- {restaurant} --------\n"
    tip_amount = total * (tip_pct / 100)
    receipt += f"Tip ({tip_pct}%):    ${tip_amount:.2f}\n"
    receipt += f"Total:       ${total:.2f}\n"
    receipt += "-----------------------------"
    return receipt

def validate_bill(bill):
    while bill <= 0:
        bill = float(input("Bill amaount: $"))
        if bill <= 0:
            print("bill amount needs to be greater than zero")
    return bill    

def get_names(people):
    names = []
    for i in range(people):
        name = input(f"Enter name for person {i + 1}: ")
        names.append(name)
    return names

