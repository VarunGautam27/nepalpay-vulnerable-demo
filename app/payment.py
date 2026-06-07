"""NepalPay - Payment processing module (Demo)."""
import yaml
import jwt
from flask import Flask, request, jsonify
from sqlalchemy import create_engine
import requests

app = Flask(__name__)
SECRET_KEY = "nepal-fintech-secret-2024"

@app.route("/api/pay", methods=["POST"])
def process_payment():
    data = request.get_json()
    # Vulnerable: JWT without algorithm verification
    token = jwt.decode(data.get("token", ""), SECRET_KEY)
    amount = data.get("amount")
    return jsonify({"status": "ok", "amount": amount})

@app.route("/api/config", methods=["GET"])
def get_config():
    # Vulnerable: YAML unsafe load (CVE-2017-18342)
    with open("config.yaml") as f:
        config = yaml.load(f)  # Should be yaml.safe_load
    return jsonify(config)
