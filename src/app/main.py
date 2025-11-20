import argparse
import json
from datetime import datetime

DB = "expanses.json"

def load():
    try:
        with open(DB, encoding='utf-8') as f:
            return json.load(f)
    except:
        return []
def save(expenses):
    with open(DB, 'w', encoding='utf-8') as f:
        json.dump(expenses, f, indent=2)

def expanse_add(description, amount):
    expenses = load()
    new_id = max([e['id'] for e in expenses], default=0) + 1
    new_expense = {
        'id': new_id,
        'date': datetime.now().strftime("%Y-%m-%d"),
        'description': description,
        'amount': amount
}
    expenses.append(new_expense)
    save(expenses)
    print(f"New expense has been added with id {new_id}")
def expense_update(expense_id, description=None, amount=None):
    expenses = load()

    for e in expenses:
        if e['id'] == expense_id:
            if description is not None:
                e['description'] = description
            if amount is not None:
                e['amount'] = amount
            save(expenses)
            print(f"Sucesfully updated expense on id: {expense_id}")
            return
    print(f"Error occured on id {expense_id}")
def expanse_delete(expense_id):
    expenses = load()

    for i, e in enumerate(expenses):
        if e['id'] == expense_id:
            expenses.pop(i)
            save(expenses)
        print(f"Expense of id {expense_id} was deleted")
        return
    print(f"Expense with id {expense_id} not found")

def expanse_list():
    expenses = load()

    if not expenses:
        print("There are no expenses!")
        return
    print(f"{'ID':<4} {'DATE':<12} {'DESCRIPTION':<25} {'AMOUNT':<10}")
    print('-' * 70)
    for e in expenses:
        print(f"{e['id']:<10} {e['date']:<12} {e['description']:<25} {e['amount']:<10}")
def summary(month=None):
    expenses = load()
    total = 0.0

    for e in expenses:
        expense_month = int(e["date"][5:7])  # np. "2025-11-20" → 11
        if month is None or expense_month == month:
            total += e["amount"]

    if month:
        month_name = datetime(datetime.now().year, month, 1).strftime("%B")
        print(f"Total expenses for {month_name}: ${total}")
    else:
        print(f"Total expenses: ${total}")

parser = argparse.ArgumentParser(description="Expense Tracker Application")
sub = parser.add_subparsers(dest = 'command', required=True)


#add
add = sub.add_parser('add', help='Adds a new expanse')
add.add_argument('--description', required=True, help='Description of expanse')
add.add_argument('--amount', type=float, required=True, help='Amount of expanse')

#update
update = sub.add_parser('update', help='Udpates existing expanse')
update.add_argument('--id', type=int, help="ID of expanse to edit")
update.add_argument('--description', help='New description to update')
update.add_argument('--amount', type=float, help='New amount to update')

#list
sub.add_parser('list', help='Show all expanses')

#summary
sum_p = sub.add_parser('summary', help='Show total expanses')
sum_p.add_argument('--month', type=int, help='Choose a month (1-12)')

#delete
delete = sub.add_parser('delete', help='Delete an expanse')
delete.add_argument('--id', type=int, required=True, help='Id of expanse to remove')

args = parser.parse_args()

if args.command == 'add':
    expanse_add(args.description, args.amount)
elif args.command == 'update':
    if args.description is None and args.amount is None:
        print("Nothing to update! Provide --description or --amount")
    else:
        expense_update(args.id, args.description, args.amount)
elif args.command == 'delete':
    expanse_delete(args.id)
elif args.command == 'list':
    expanse_list()
elif args.command == 'summary':
    summary(args.month)
