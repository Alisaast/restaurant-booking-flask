from flask import Flask, render_template, request, redirect
from database import get_db, query_db

app = Flask(__name__)
app.config["DATABASE"] = "instance/bookings.db"

# СТОЛИКИ
TABLES = {
    1: ("Малий стіл", 4),
    2: ("Малий стіл", 4),
    3: ("Малий стіл", 4),
    4: ("Малий стіл", 4),
    5: ("Малий стіл", 4),

    6: ("Горизонтальний стіл", 6),
    7: ("Горизонтальний стіл", 6),
    8: ("Горизонтальний стіл", 6),

    9: ("Вертикальний стіл", 8),
    10: ("Вертикальний стіл", 8),
    11: ("Вертикальний стіл", 8),
    12: ("Вертикальний стіл", 8),
    13: ("Вертикальний стіл", 8),
    14: ("Вертикальний стіл", 8),

    101: ("VIP", 10),
    102: ("VIP", 10),
    103: ("VIP", 10),
}


@app.route("/")
def index():
    return render_template("date_time.html")


@app.route("/hall")
def hall():
    date = request.args.get("date")
    time = request.args.get("time")

    if not date or not time:
        return redirect("/")

    # Отримуємо зайняті на цю дату/час
    booked_rows = query_db(
        "SELECT table_id FROM bookings WHERE date = ? AND time = ?",
        (date, time)
    )
    booked = {row["table_id"] for row in booked_rows}

    return render_template("hall.html",
                           tables=TABLES,
                           booked=booked,
                           date=date,
                           time=time)


@app.route("/booking")
def booking():
    table_id = request.args.get("table", type=int)
    date = request.args.get("date")
    time = request.args.get("time")

    if not table_id or table_id not in TABLES:
        return "Помилка: стіл не знайдено", 400

    table_type, max_people = TABLES[table_id]
    pretty_number = table_id - 100 if table_id >= 101 else table_id

    return render_template("booking.html",
                           table_id=table_id,
                           pretty_number=pretty_number,
                           table_type=table_type,
                           max_people=max_people,
                           date=date,
                           time=time)


@app.route("/success", methods=["POST"])
def success():
    name = request.form["name"]
    phone = request.form["phone"]
    guests = int(request.form["guests"])
    date = request.form["date"]
    time = request.form["time"]
    table_id = int(request.form["table_id"])

    # Перевірка зайнятості
    existing = query_db(
        "SELECT * FROM bookings WHERE table_id = ? AND date = ? AND time = ?",
        (table_id, date, time),
        one=True
    )

    if existing:
        return f"❌ Столик №{table_id} вже заброньований на {date} о {time}.", 400

    # Зберігаємо
    db = get_db()
    db.execute(
        "INSERT INTO bookings (name, phone, guests, date, time, table_id) VALUES (?, ?, ?, ?, ?, ?)",
        (name, phone, guests, date, time, table_id)
    )
    db.commit()

    return render_template("success.html",
                           name=name,
                           phone=phone,
                           guests=guests,
                           date=date,
                           time=time,
                           table_id=table_id)



@app.route("/admin")
def admin_panel():
    bookings = query_db("SELECT * FROM bookings ORDER BY date, time")
    return render_template("admin.html", bookings=bookings)


if __name__ == "__main__":
    app.run(debug=True)
