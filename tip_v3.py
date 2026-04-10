
import tip_helpers

total_spend = 0
running = True
while running:
    restaurant = input("Restaurant name: ")
    bill = tip_helpers.validate_bill(0)


    tip_pct = float(input("Tip %: "))
    people  = int(input("People splitting: "))
    names   = tip_helpers.get_names(people)


    tip_amount = tip_helpers.calculate_tip(bill, tip_pct)
    grand_total = tip_helpers.calculate_total(bill, tip_amount)
    per_person  = tip_helpers.calculate_per_person(grand_total, people)
    message     = tip_helpers.tip_message(tip_pct)
    receipt = tip_helpers.format_receipt(restaurant, grand_total, tip_pct)

    print(receipt)
    

    again = input("\nCalculate another? (yes/no): ")
    if again != "yes":
        running = False

    total_spend += grand_total

    

print("Thanks for using Tip Calculator!")
print(f"Total spent today: ${total_spend:.2f}")
