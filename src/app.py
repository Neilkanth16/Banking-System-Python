from flask import Flask, jsonify, request
from config import Config
from models.account import db, Account

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

@app.route("/")
def home():
    return jsonify({"message": "Bank API with PostgreSQL connected!"})


# ---------------------- CREATE ACCOUNT ----------------------
@app.route("/accounts", methods=["POST"])
def create_account():
    data = request.json

    # Ensure required fields
    required = ["holder_name", "account_number", "account_type"]
    for field in required:
        if field not in data:
            return jsonify({"error": f"'{field}' is required"}), 400

    # Create account
    new_acc = Account(
        holder_name=data["holder_name"],
        account_number=data["account_number"],
        balance=data.get("balance", 0.0),
        account_type=data["account_type"]
    )

    db.session.add(new_acc)
    db.session.commit()

    return jsonify({
        "message": "Account created successfully!",
        "account": new_acc.to_dict()
    }), 201


# ---------------------- GET ALL ACCOUNTS ----------------------
@app.route("/accounts", methods=["GET"])
def get_accounts():
    accounts = Account.query.all()
    return jsonify({"accounts": [acc.to_dict() for acc in accounts]})


# ---------------------- GET SINGLE ACCOUNT ----------------------
@app.route("/accounts/<int:id>", methods=["GET"])
def get_account(id):
    acc = Account.query.get_or_404(id)
    return jsonify(acc.to_dict())


# ---------------------- UPDATE ACCOUNT ----------------------
@app.route("/accounts/<int:id>", methods=["PUT"])
def update_account(id):
    acc = Account.query.get_or_404(id)
    data = request.json

    acc.holder_name = data.get("holder_name", acc.holder_name)
    acc.account_number = data.get("account_number", acc.account_number)
    acc.balance = data.get("balance", acc.balance)
    acc.account_type = data.get("account_type", acc.account_type)

    db.session.commit()

    return jsonify({"message": "Account updated!", "account": acc.to_dict()})


# ---------------------- DELETE ACCOUNT ----------------------
@app.route("/accounts/<int:id>", methods=["DELETE"])
def delete_account(id):
    acc = Account.query.get_or_404(id)

    db.session.delete(acc)
    db.session.commit()

    return jsonify({"message": "Account deleted!"})


# ---------------------- RUN APP ----------------------
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)


