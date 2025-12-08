from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Account(db.Model):
    __tablename__ = "accounts"

    id = db.Column(db.Integer, primary_key=True)
    holder_name = db.Column(db.String(100), nullable=False)
    account_number = db.Column(db.String(20), unique=True, nullable=False)
    balance = db.Column(db.Float, default=0.0)
    account_type = db.Column(db.String(20), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "holder_name": self.holder_name,
            "account_number": self.account_number,
            "balance": self.balance,
            "account_type": self.account_type
        }
