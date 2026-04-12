from flask import Flask, render_template, request, redirect
import mysql.connector
import os

app = Flask(__name__)

BUDGET = 5000

# ✅ SAFE DB CONNECTION (FIXED FOR RENDER)
def get_db():
    try:
        return mysql.connector.connect(
            host=os.getenv("mysql.railway.internal"),
            user=os.getenv("root"),
            password=os.getenv("uMIHnXwWNSuNEnDVRwYgXLHsuopzIbqp"),
            database=os.getenv("railway"),
            port=int(os.getenv("3306"))
        )
    except Exception as e:
        print("DB ERROR:", e)
        return None

# HOME
@app.route('/')
def index():
    db = get_db()

    if db is None:   # 🔥 ADDED
        return "Database connection failed"

    cursor = db.cursor(dictionary=True)

    category = request.args.get('category')
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')

    query = "SELECT * FROM expenses WHERE 1=1"
    values = []

    if category and category.strip():
        query += " AND category=%s"
        values.append(category)

    if start_date:
        query += " AND date >= %s"
        values.append(start_date)

    if end_date:
        query += " AND date <= %s"
        values.append(end_date)

    query += " ORDER BY date DESC"

    cursor.execute(query, values)
    expenses = cursor.fetchall()

    # MONTHLY BUDGET
    cursor.execute("""
        SELECT DATE_FORMAT(date, '%Y-%m') as month, SUM(amount) as total
        FROM expenses
        GROUP BY month
        ORDER BY month DESC
        LIMIT 1
    """)
    month_data = cursor.fetchone()

    current_month = month_data['month'] if month_data else "N/A"
    total = float(month_data['total']) if month_data else 0
    remaining = BUDGET - total

    # CATEGORY CHART
    cursor.execute("SELECT category, SUM(amount) as total FROM expenses GROUP BY category")
    data = cursor.fetchall()
    categories = [d['category'] for d in data]
    amounts = [float(d['total']) for d in data]

    # MONTH LIST
    cursor.execute("SELECT DISTINCT DATE_FORMAT(date, '%Y-%m') as month FROM expenses ORDER BY month DESC")
    mlist = cursor.fetchall()
    months = [m['month'] for m in mlist]

    # DAILY DATA
    cursor.execute("SELECT DATE(date) as day, SUM(amount) as total FROM expenses GROUP BY day")
    ddata = cursor.fetchall()
    days = [str(d['day']) for d in ddata]
    damounts = [float(d['total']) for d in ddata]

    return render_template(
        "index.html",
        expenses=expenses,
        total=total,
        remaining=remaining,
        budget=BUDGET,
        current_month=current_month,
        categories=categories,
        amounts=amounts,
        months=months,
        days=days,
        damounts=damounts
    )

# ADD
@app.route('/add', methods=['POST'])
def add():
    db = get_db()
    if db is None:
        return "Database connection failed"

    cursor = db.cursor()

    cursor.execute(
        "INSERT INTO expenses (name, amount, category, date) VALUES (%s,%s,%s,%s)",
        (request.form['name'], request.form['amount'], request.form['category'], request.form['date'])
    )

    db.commit()
    return redirect('/')

# DELETE
@app.route('/delete/<int:id>')
def delete(id):
    db = get_db()
    if db is None:
        return "Database connection failed"

    cursor = db.cursor()

    cursor.execute("DELETE FROM expenses WHERE id=%s", (id,))
    db.commit()

    return redirect('/')

# EDIT PAGE
@app.route('/edit/<int:id>')
def edit(id):
    db = get_db()
    if db is None:
        return "Database connection failed"

    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM expenses WHERE id=%s", (id,))
    e = cursor.fetchone()

    return render_template("edit.html", e=e)

# UPDATE
@app.route('/update/<int:id>', methods=['POST'])
def update(id):
    db = get_db()
    if db is None:
        return "Database connection failed"

    cursor = db.cursor()

    cursor.execute(
        "UPDATE expenses SET name=%s, amount=%s, category=%s, date=%s WHERE id=%s",
        (request.form['name'], request.form['amount'], request.form['category'], request.form['date'], id)
    )

    db.commit()
    return redirect('/')

# EXPORT CSV
@app.route('/export')
def export():
    db = get_db()
    if db is None:
        return "Database connection failed"

    cursor = db.cursor()

    cursor.execute("SELECT name, amount, category, date FROM expenses")
    data = cursor.fetchall()

    csv = "Name,Amount,Category,Date\n"
    for row in data:
        csv += f"{row[0]},{row[1]},{row[2]},{row[3]}\n"

    return app.response_class(
        csv,
        mimetype='text/csv',
        headers={"Content-Disposition": "attachment;filename=expenses.csv"}
    )

# RUN
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)