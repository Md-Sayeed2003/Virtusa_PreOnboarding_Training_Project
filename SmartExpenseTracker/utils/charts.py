from collections import defaultdict

def draw_charts(fig, axes, data):
    ax_pie, ax_line, ax_bar = axes

    ax_pie.clear()
    ax_line.clear()
    ax_bar.clear()

    if not data:
        for ax in [ax_pie, ax_line, ax_bar]:
            ax.text(0.5, 0.5, "No data for this period", ha="center", va="center")
        fig.tight_layout()
        return

    cat_totals = defaultdict(float)
    for d in data:
        cat_totals[d["category"]] += float(d["amount"])

    
    ax_pie.pie(cat_totals.values(),labels =cat_totals.keys(), autopct="%1.1f%%", radius = 1.5)
    ax_pie.set_title("Spending by Category")
    ax_pie.set_aspect('equal')

    sorted_data = sorted(data, key=lambda x: x["date"])
    cumulative = []
    total = 0

    for d in sorted_data:
        total += float(d["amount"])
        cumulative.append(total)

    ax_line.plot(range(len(cumulative)), cumulative, marker="o")
    ax_line.set_title("Cumulative Spending")
    ax_line.set_xlabel("Transactions")
    ax_line.set_ylabel("Amount")

    day_totals = defaultdict(float)
    for d in data:
        day = d["date"]
        day_totals[day] += float(d["amount"])

    ax_bar.bar(day_totals.keys(), day_totals.values())
    ax_bar.set_title("Daily Expenses")
    ax_bar.set_xlabel("Date")
    ax_bar.set_ylabel("Amount")

    ax_bar.tick_params(axis='x', rotation=45)

    fig.tight_layout()