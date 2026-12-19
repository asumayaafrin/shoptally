import csv
import io
import pymysql
from flask import Flask, render_template, request
from matcher import match_bills

app = Flask(__name__)


def get_bills():
    conn = pymysql.connect(host="localhost", user="shop", password="shop123", database="shoptally")
    cur = conn.cursor()
    cur.execute("SELECT id, customer, amount, bill_date FROM bills")
    bills = cur.fetchall()
    conn.close()
    return bills


@app.route("/", methods=["GET", "POST"])
def index():
    results = None
    unmatched = []
    summary = None
    if request.method == "POST":
        file = request.files["statement"]
        text = file.read().decode("utf-8")
        payments = list(csv.DictReader(io.StringIO(text)))
        results, unmatched = match_bills(get_bills(), payments)
        summary = {
            "billed": sum(r["bill_amount"] for r in results),
            "collected": sum(r["paid_total"] for r in results if r["status"] == "PAID"),
            "pending": sum(r["bill_amount"] for r in results if r["status"] == "PENDING"),
            "issues": sum(1 for r in results if r["status"] in ("DOUBLE", "WRONG AMOUNT")),
        }
    return render_template("index.html", results=results, unmatched=unmatched, summary=summary)
