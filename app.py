from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

def calculate_rent(prev_unit, curr_unit, rate_per_unit, base_rent, previous_due, advance):
    units_consumed = max(curr_unit - prev_unit, 0)
    electricity_amount = units_consumed * rate_per_unit
    total_rent = base_rent + electricity_amount + previous_due - advance
    return units_consumed, electricity_amount, total_rent

@app.route("/", methods=["GET", "POST"])
def home():
    data = {
        "floor": "",
        "room": "",
        "prev_unit": 0,
        "curr_unit": 0,
        "rate": 0,
        "rent": 0,
        "due": 0,
        "advance": 0,
        "total": 0,
        "date_time": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    }

    if request.method == "POST":
        try:
            data["floor"] = request.form.get("floor", "")
            data["room"] = request.form.get("room", "")
            data["prev_unit"] = request.form.get("prev_unit", 0)
            data["curr_unit"] = request.form.get("curr_unit", 0)
            data["rate"] = request.form.get("rate", 0)
            data["rent"] = request.form.get("rent", 0)
            data["due"] = request.form.get("due", 0)
            data["advance"] = request.form.get("advance", 0)

            # Convert to float for calculation
            prev_unit = float(data["prev_unit"] or 0)
            curr_unit = float(data["curr_unit"] or 0)
            rate = float(data["rate"] or 0)
            rent_val = float(data["rent"] or 0)
            due = float(data["due"] or 0)
            advance = float(data["advance"] or 0)

            units, electricity, total = calculate_rent(prev_unit, curr_unit, rate, rent_val, due, advance)
            data["total"] = total
        except:
            data["total"] = 0

    return render_template("index.html", data=data)

if __name__ == "__main__":
    app.run()
