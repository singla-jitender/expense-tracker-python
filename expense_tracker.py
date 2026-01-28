expenses = []

def add_expense(amount, category):
    expenses.append({"amount": amount, "category": category})

def show_expenses():
    for e in expenses:
        print(e["category"], ":", e["amount"])

add_expense(200, "Food")
add_expense(500, "Travel")
show_expenses()
