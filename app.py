import matplotlib.pyplot as plt
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Home Page
@app.route('/')
def home():
    return render_template("index.html")


# Add Expense
@app.route('/add', methods=['GET', 'POST'])
def add():

    if request.method == 'POST':

        title = request.form['title']
        amount = request.form['amount']
        category = request.form['category']
        date = request.form['date']

        conn = sqlite3.connect("database.db")

        conn.execute(
            "INSERT INTO expenses(title, amount, category, date) VALUES(?,?,?,?)",
            (title, amount, category, date)
        )

        conn.commit()
        conn.close()

        return redirect('/expenses')

    return render_template("add_expense.html")


# View Expenses
@app.route('/expenses')
def expenses():

    conn = sqlite3.connect("database.db")

    data = conn.execute(
        "SELECT * FROM expenses"
    ).fetchall()

    conn.close()

    return render_template(
        "expenses.html",
        expenses=data
    )


# Delete Expense
@app.route('/delete/<int:id>')
def delete(id):

    conn = sqlite3.connect("database.db")

    conn.execute(
        "DELETE FROM expenses WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/expenses')


@app.route('/dashboard')
def dashboard():

    conn = sqlite3.connect("database.db")

    result = conn.execute(
        "SELECT SUM(amount) FROM expenses"
    ).fetchone()

    total = result[0] if result[0] is not None else 0

    category_data = conn.execute(
        """
        SELECT category, SUM(amount)
        FROM expenses
        GROUP BY category
        """
    ).fetchall()

    conn.close()

    budget = 5000

    if total > budget:
        message = "⚠ Budget Exceeded!"
    else:
        message = "✅ Within Budget"

    labels = []
    amounts = []

    for row in category_data:
        labels.append(row[0])
        amounts.append(row[1])

    if amounts:
        plt.figure(figsize=(5,5))
        plt.pie(amounts, labels=labels, autopct='%1.1f%%')
        plt.title("Expense Distribution")
        plt.savefig("static/chart.png")
        plt.close()

    return render_template(
        "dashboard.html",
        total=total,
        budget=budget,
        message=message,
        category_data=category_data
    )
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):

    conn = sqlite3.connect("database.db")

    if request.method == 'POST':

        title = request.form['title']
        amount = request.form['amount']
        category = request.form['category']
        date = request.form['date']

        conn.execute(
            """
            UPDATE expenses
            SET title=?, amount=?, category=?, date=?
            WHERE id=?
            """,
            (title, amount, category, date, id)
        )

        conn.commit()
        conn.close()

        return redirect('/expenses')

    expense = conn.execute(
        "SELECT * FROM expenses WHERE id=?",
        (id,)
    ).fetchone()

    conn.close()

    return render_template(
        "edit_expense.html",
        expense=expense
    )
if __name__ == "__main__":
    app.run(debug=True)