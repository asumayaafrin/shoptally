from datetime import datetime, timedelta
from decimal import Decimal

def get_name(narration):
    return narration.split("/")[-1].strip().lower()

def match_bills(bills, payments):
    bill_by_name = {}
    for bill_id, customer, amount, bill_date in bills:
        bill_by_name[customer.lower()] = (bill_id, customer, Decimal(str(amount)), bill_date)

    pay_map = {}
    matched_by = {}
    unmatched = []
    for p in payments:
        name = get_name(p["narration"])
        if name in bill_by_name:
            pay_map.setdefault(name, []).append((p["utr"], Decimal(str(p["amount"]))))
            matched_by[name] = "Name"
        else:
            unmatched.append(p)

    still_unmatched = []
    for p in unmatched:
        amount = Decimal(str(p["amount"]))
        pay_date = datetime.strptime(p["date"].strip(), "%Y-%m-%d").date()
        candidates = []
        for name, (bill_id, customer, bill_amount, bill_date) in bill_by_name.items():
            if name in pay_map:
                continue
            if bill_amount == amount and bill_date <= pay_date <= bill_date + timedelta(days=7):
                candidates.append(name)
        if len(candidates) == 1:
            name = candidates[0]
            pay_map[name] = [(p["utr"], amount)]
            matched_by[name] = "Amount + Date"
        else:
            still_unmatched.append(p)

    results = []
    for name, (bill_id, customer, bill_amount, bill_date) in bill_by_name.items():
        paid = pay_map.get(name, [])
        utrs = [u for u, a in paid]
        total = sum((a for u, a in paid), Decimal("0"))

        if len(paid) == 0:
            status = "PENDING"
        elif len(set(utrs)) < len(utrs):
            status = "DOUBLE"
        elif total != bill_amount:
            status = "WRONG AMOUNT"
        else:
            status = "PAID"

        results.append({"bill_id": bill_id, "customer": customer, "bill_amount": bill_amount,
                        "paid_total": total, "status": status, "matched_by": matched_by.get(name, "-")})
    return results, still_unmatched
