# 
import tip_helpers
import db_helpers

db_helpers.create_table()

total_spend = 0
running = True

while running:
    print("\nWhat would you like to do?")
    print("1 - Calculate a tip")
    print("2 - View history")
    print("3 - Delete history")
    print("4 - Quit")
    choice = input("\nEnter 1, 2, 3 or 4: ")

    if choice == "1":
        restaurant = input("Restaurant name: ")
        bill       = tip_helpers.validate_bill(0)
        tip_pct    = float(input("Tip %: "))
        people     = int(input("People splitting: "))
        names      = tip_helpers.get_names(people)

        tip_amount  = tip_helpers.calculate_tip(bill, tip_pct)
        grand_total = tip_helpers.calculate_total(bill, tip_amount)
        per_person  = tip_helpers.calculate_per_person(grand_total, people)
        message     = tip_helpers.tip_message(tip_pct)
        receipt     = tip_helpers.format_receipt(restaurant, grand_total, tip_pct)

        print(receipt)
        print(message)
        for name in names:
            print(f"  {name} owes ${per_person:.2f}")

        db_helpers.save_bill(restaurant, bill, tip_pct, grand_total)
        print("Bill saved!")

        total_spend += grand_total

    elif choice == "2":
        print("\n--- Last 10 bills ---")
        history = db_helpers.get_history()
        if len(history) == 0:
            print("No bills saved yet.")
        else:
            for row in history:
                print(f"{row[4]}  {row[0]:<20} ${row[3]:.2f}  ({row[2]}% tip)")

    elif choice == "3":
        db_helpers.delete_history()
        print("History Deleted")


    elif choice == "4":
        running = False

print("Thanks for using Tip Calculator!")
print(f"Total spent this session: ${total_spend:.2f}")
all_time_total = db_helpers.get_total_spent()
favourite = db_helpers.get_favourite_restaurant()
print(f"All time total spent: ${all_time_total:.2f}")
print(f"Your favourite restaurant: {favourite}")