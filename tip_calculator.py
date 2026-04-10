import math

# These are variables. The # symbol means a comment — Python ignores it.
bill_amount = 85.50      # a decimal number (called a float)
num_people = 4           # a whole number (called an int)
restaurant = "Taco Palace"  # text (called a string)



name = "Maria"
age = 28
print("Name:", name, "Age:", age)

name = input("What is your name? ")
print("Nice to meet you,", name)
age = int(input("How old are you? "))

restaurant = (input("What is the name of the restaurant? "))
bill    = float(input("What was the bill amount? $"))
tip_pct = float(input("What tip % would you like to leave? "))
people  = int(input("How many people are splitting? "))

tip_15 = bill * (15 / 100)
tip_18 = bill * (18 / 100)
tip_20 = bill * (20 / 100)

total_15 = bill + tip_15
total_18 = bill + tip_18
total_20 = bill + tip_20

per_person_15 = (total_15 / people)
per_person_18 = (total_18 / people)
per_person_20 = (total_20 / people)


tip_amount = bill * (tip_pct / 100)
grand_total = bill + tip_amount
per_person = (math.ceil(grand_total / people))

print("")
print(f"-------- {restaurant} ---------")
print("---------- Receipt ----------")
print(f"Bill:         ${bill:.2f}")
print(f"Tip ({tip_pct}%):    ${tip_amount:.2f}")
print(f"Total:        ${grand_total:.2f}")
print(f"Each person:  ${per_person:.2f}")
print("-----------------------------")

print("")
print(f"Bill:         ${bill:.2f}")
print("------------------ Tip Opt -------------------")
print(f"15%  →  tip $ {tip_15:.2f}  total $ {bill + tip_15:.2f} each ${per_person_15:.2f} ")
print(f"18%  →  tip $ {tip_18:.2f}  total $ {bill + tip_18:.2f} each ${per_person_18:.2f} ")
print(f"20%  →  tip $ {tip_20:.2f}  total $ {bill + tip_20:.2f} each ${per_person_20:.2f} ")
print("----------------------------------------------")

if tip_pct >= 20:
    print("Generous tipper!")
elif tip_pct >= 15:
    print("Standard tip, thanks!")
else:
    print("Consider tipping a bit more.")

people = ["Maria", "Jame", "Sofia"]

for person in people:
        print(f"{person} owes $24.00")

answer = ""

while answer != "quit":
    answer = input("Type a word (or 'quit' to stop): ")
    print(f"You typed: {answer}")

print("Goodbye!")
       