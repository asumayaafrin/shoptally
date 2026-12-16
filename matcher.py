from decimal import Decimal


def get_name(narration):
    return narration.split("/")[-1].strip().lower()


def match_bills(bills, payments):
    bill_by_name = {}
    for bill_id, customer, amount in bills:
        bill_by_name[customer.lower()] = (bill_id, customer, Decimal(str(amount)))

    pay_map = {}
    unmatched = []
    for p in payments:
        name = get_name(p["narration"])
        if name in bill_by_name:
            pay_map.setdefault(name, []).append((p["utr"], Decimal(str(p["amount"]))))
        else:
            unmatched.append(p)

    results = []
    for name, (bill_id, customer, bill_amount) in bill_by_name.items():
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

        results.append({
            "bill_id": bill_id,
            "customer": customer,
            "bill_amount": bill_amount,
            "paid_total": total,
            "status": status,
        })
    return results, unmatched
