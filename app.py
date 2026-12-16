import csv
import io
import pymysql
from flask import Flask, render_template, request
from matcher import match_bills

app = Flask(__name__)


def get_bills():
    conn = pymysql.connect(host="localhost", user="shop", password="shop123", database="shoptally")
    cur = conn.cursor()
    cur.execute("SELECT id, customer, amount FROM bills")
    bills = cur.fetchall()
    conn.close()
    return bills


@app.route("/", methods=["GET", "POST"])
def index():
    results = None
    unmatched = []
    if request.method == "POST":
        file = request.files["statement"]
        text = file.read().decode("utf-8")
        payments = list(csv.DictReader(io.StringIO(text)))
        results, unmatched = match_bills(get_bills(), payments)
    return render_template("index.html", results=results, unmatched=unmatched)
