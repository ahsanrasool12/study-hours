from decimal import Decimal, InvalidOperation

from flask import Flask, render_template, request

app = Flask(__name__)

TITLE = "weekly study planner calculator"


@app.route("/", methods=["GET", "POST"])
def index():
    hours = ""
    days = ""
    total = None
    error = None

    if request.method == "POST":
        hours = request.form.get("hours", "").strip()
        days = request.form.get("days", "").strip()

        try:
            daily_hours = Decimal(hours)
            study_days = int(days)

            if not daily_hours.is_finite():
                raise ValueError

            if not (0 <= daily_hours <= 24 and 1 <= study_days <= 7):
                raise ValueError

            total = format(daily_hours * study_days, ".2f").rstrip("0").rstrip(".")
        except (InvalidOperation, ValueError):
            error = "Enter 0 to 24 hours per day and 1 to 7 whole days."

    return render_template(
        "index.html",
        title=TITLE,
        hours=hours,
        days=days,
        total=total,
        error=error
    )