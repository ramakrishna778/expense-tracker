from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///expenses.db"

db = SQLAlchemy(app)


class Expense(db.Model):
    id = db.Column(
        db.Integer,
        primary_key=True
    )

    amount = db.Column(
        db.Float,
        nullable=False
    )

    category = db.Column(
        db.String(100),
        nullable=False
    )


with app.app_context():
    db.create_all()


@app.route("/")
def home():
    return "Expense Tracker Running"


@app.route("/expenses", methods=["POST"])
def add_expense():

    data = request.json

    expense = Expense(
        amount=data["amount"],
        category=data["category"]
    )

    db.session.add(expense)

    db.session.commit()

    return jsonify({
        "message": "Expense added"
    })


@app.route("/expenses", methods=["GET"])
def get_expenses():

    expenses = Expense.query.all()

    result = []

    for e in expenses:

        result.append({
            "id": e.id,
            "amount": e.amount,
            "category": e.category
        })

    return jsonify(result)


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )