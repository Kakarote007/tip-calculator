import math
total_spend = 0
running = True

while running:
    restaurant = input("Restaurant name: ")
    bill = 0
    while bill <= 0:
        bill = float(input("Bill amount: $"))
        if bill <= 0:
            print(f"Bill amount need to be greater than zero")
    tip_pct    = float(input("Tip %: "))
    people     = int(input("People splitting: "))
    names      = []

    for i in range(people):
        name = input(f"Enter name for person {i + 1}: ")
        names.append(name)

    

    tip_amount = bill * (tip_pct / 100)
    grand_total = bill + tip_amount
    per_person = math.ceil(grand_total / people)

    

    print(f"\n------- {restaurant} --------")
    print(f"Total:      ${grand_total:.2f}")
    print(f"Each person: ${per_person:.2f}")
    for name in names:
        print(f"{name} owes ${per_person:.2f}")

 



    if tip_pct >= 20:
        print("Generous tipper!")
    elif tip_pct >= 15:
        print("Standard tip.")
    else:
        print("Consider tipping a bit more.")

    again = input("\nCalculate another? (yes/no): ")
    if again != "yes":
        running = False 



   
   
    total_spend += grand_total
    
    

print("Thanks for using Tip Calculator!")
print(f"Total spent across all restaurants: ${total_spend:.2f}")