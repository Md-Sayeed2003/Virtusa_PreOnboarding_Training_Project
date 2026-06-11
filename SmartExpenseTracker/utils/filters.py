from datetime import datetime

def filter_data(data, month=None, year=None):
    if not month or not year:
        return data

    result = []
    for d in data:
        dt = datetime.strptime(d["date"], "%Y-%m-%d")
        if dt.month == month and dt.year == year:
            result.append(d)
    return result