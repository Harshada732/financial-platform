from flask import Flask, jsonify

app = Flask(__name__)

# Health Check API
@app.route("/")
def home():
    return jsonify({
        "message": "Financial Platform API is running",
        "status": "healthy"
    })


# Account API
@app.route("/account")
def account():
    return jsonify({
        "account_id": "ACC001",
        "customer_name": "Harshada",
        "balance": 50000
    })


# Transaction API
@app.route("/transaction")
def transaction():
    return jsonify({
        "transaction_id": "TXN001",
        "amount": 1000,
        "status": "success"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)