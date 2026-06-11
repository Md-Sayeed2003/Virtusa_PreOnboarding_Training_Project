from collections import defaultdict

def get_insights(data):
    if not data:
        return "No insights"

    total = sum(float(d["amount"]) for d in data)

    cat = defaultdict(float)
    for d in data:
        cat[d["category"]] += float(d["amount"])

    top = max(cat, key=cat.get)

    return f"Total ₹{total:.2f} | Top: {top}"