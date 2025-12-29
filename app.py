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
        "prev_unit": "",
        "curr_unit": "",
        "rate": "",
        "rent": "",
        "due": "",
        "advance": "",
        "total": "",
        "date_time": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    }

    if request.method == "POST":
        try:
            data["floor"] = request.form.get("floor")
            data["room"] = request.form.get("room")
            data["prev_unit"] = request.form.get("prev_unit")
            data["curr_unit"] = request.form.get("curr_unit")
            data["rate"] = request.form.get("rate")
            data["rent"] = request.form.get("rent")
            data["due"] = request.form.get("due")
            data["advance"] = request.form.get("advance")

            # Convert to float for calculation
            prev_unit = float(data["prev_unit"])
            curr_unit = float(data["curr_unit"])
            rate = float(data["rate"])
            rent_val = float(data["rent"])
            due = float(data["due"])
            advance = float(data["advance"])

            units, electricity, total = calculate_rent(prev_unit, curr_unit, rate, rent_val, due, advance)
            data["total"] = total
        except:
            data["total"] = 0

    return render_template("index.html", data=data)

if __name__ == "__main__":
    app.run()
