# app.py
from flask import Flask, render_template, request, redirect, url_for
import tip_helpers
import db_helpers

app = Flask(__name__)
db_helpers.create_table()

@app.route("/")
def home():
    history = db_helpers.get_history()
    total = db_helpers.get_total_spent()
    favourite = db_helpers.get_favourite_restaurant()
    return render_template("home.html",
        history=history,
        total=total,
        favourite=favourite
    )

@app.route("/calculate", methods=["POST"])
def calculate():
    restaurant = request.form["restaurant"]
    bill       = float(request.form["bill"])
    tip_pct    = float(request.form["tip_pct"])
    people     = int(request.form["people"])
    names_input = request.form.get("names", "")
    if names_input.strip() == "":
        names = [f"Person {i+1}" for i in range(people)]
    else:
        names = [name.strip() for name in names_input.split(",")]

    tip_amount  = tip_helpers.calculate_tip(bill, tip_pct)
    grand_total = tip_helpers.calculate_total(bill, tip_amount)
    per_person  = tip_helpers.calculate_per_person(grand_total, people)
    message     = tip_helpers.tip_message(tip_pct)

    db_helpers.save_bill(restaurant, bill, tip_pct, grand_total)

    return render_template("result.html",
        restaurant=restaurant,
        grand_total=grand_total,
        tip_amount=tip_amount,
        tip_pct=tip_pct,
        per_person=per_person,
        message=message,
        people=people,
        names=names
    )

@app.route("/delete", methods=["POST"])
def delete():
    db_helpers.delete_history()
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=False)