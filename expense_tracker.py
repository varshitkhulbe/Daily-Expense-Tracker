import json
from datetime import datetime
import csv
def load_expenses(filename='expenses.json'):
    try:
        with open('expenses.json','r') as f:
            expenses=json.load(f)
            return expenses
    except FileNotFoundError:
        return [
            {"date": "2025-08-01", "category": "food", "amount": 150.0, "note": "lunch"},
            {"date": "2025-08-02", "category": "travel", "amount": 300.0, "note": "bus ticket"},
            {"date": "2025-08-03", "category": "shopping", "amount": 500.0, "note": "clothes"},
            {"date": "2025-08-04", "category": "food", "amount": 100.0, "note": "snacks"},
            {"date": "2025-08-05", "category": "entertainment", "amount": 200.0, "note": "movie"},
        ]
def save_expenses(expenses):
    with open('expenses.json','w') as f:
        json.dump(expenses,f, indent=4)

def add_expense(expenses, date, category, amount, note=""):
        try:
            datetime.strptime(date, '%Y-%m-%d')
        except ValueError:
            raise ValueError("Invalid date format. Please use YYYY-MM-DD.")
            
        if amount<=0:
                raise ValueError("Amount must be greater than zero.")
        category= category.strip().lower()
        
        new_expense ={
        "date":date,
        "category":category,
        "amount":amount,
        "note":note
    }
        expenses.append(new_expense)
        return expenses

def view_expenses(expenses, sort_by=None):
    if not expenses:
        return []
   
    if sort_by== 'amount':
        return sorted(expenses,key=lambda x:x['amount'])
    elif sort_by == 'date':
        return sorted(expenses,key=lambda x:datetime.strptime(x['date'], '%Y-%m-%d'))
    else:
        return expenses
            
def delete_expense(expenses,index):
    if index<0 or index>=len(expenses):
            raise IndexError("Invalid index. Please try again.")
    deleted= expenses.pop(index)
    return deleted,expenses
            

def monthly_report(expenses,month):
    monthly_expenses=[
        exp for exp in expenses if exp["date"].startswith(month)
    ]
    if not monthly_expenses:
        return None
    
    category_totals={}
    for exp in monthly_expenses:
        category_totals[exp["category"]]=category_totals.get(exp["category"],0)+exp["amount"]
        
    daily_totals={}
    for exp in monthly_expenses:
        daily_totals[exp["date"]]=daily_totals.get(exp["date"],0)+exp["amount"]
    
    highest_day=max(daily_totals,key=daily_totals.get)
    average_spending=sum(daily_totals.values())/len(daily_totals)
    
    return {
        "category_totals": category_totals,
        "daily_totals": daily_totals,  
        "highest_day": highest_day,
        "highest_day_total": daily_totals[highest_day],
        "average_spending": average_spending
    }

def export_monthly_report_csv(report_data, month, filename=None):
    if not filename:
        filename = f"monthly_report_{month}.csv"
    with open(filename, mode="w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Category", "Total Spent"])
        for category, total in report_data["category_totals"].items():
            writer.writerow([category, f"{total:.2f}"])
        writer.writerow([])
        writer.writerow(["Highest Spending Day", report_data["highest_day"]])
        writer.writerow(["Amount Spent", f"{report_data['highest_day_total']:.2f}"])
        writer.writerow([])
        writer.writerow(["Average Daily Spending", f"{report_data['average_spending']:.2f}"])
    return filename
    
def main():
    expenses= load_expenses()
    while True:
        print("\nExpense Tracker Menu:")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Monthly Report")
        print("5. Exit")
        
        choice = input("Enter your choice: ").strip()
        
        if choice == '1':
            try:
                date=input("Enter date (YYYY-MM-DD): ").strip()
                category = input("Enter category: ").strip()
                amount = float(input("Enter amount: ").strip())
                note = input("Enter note (optional): ").strip()
                add_expense(expenses, date, category, amount, note)
                save_expenses(expenses)
                print("Expense added successfully.")
            except ValueError as e:
                print(f"Error: {e}")
                
        elif choice == '2':
            sort_choice= input("Sort by (1) amount (2)date or press Enter to skip: ").strip()
            sort_key= None
            if sort_choice== "1":
                sort_key = 'amount'
            elif sort_choice == "2":
                sort_key = 'date'
            exps = view_expenses(expenses, sort_key)
            if not exps:
                print("No expenses found.")
            else:
                for i, exp in enumerate(exps,1):
                    print(f"{i}. {exp['date']} - {exp['category']} - ${exp['amount']:.2f} - {exp['note']}")
                    
        elif choice == '3':
            try:
              for i, exp in enumerate(expenses, 1):
                print(f"{i}. {exp['date']} - {exp['category']} - ${exp['amount']:.2f} - {exp['note']}")
              idx= input("Enter the index of the expense to delete: ").strip()
              deleted, expenses = delete_expense(expenses, idx)
              save_expenses(expenses)
              print(f"Deleted expense: {deleted['date']} - {deleted['category']} - ${deleted['amount']:.2f} - {deleted['note']}")
            except (ValueError, IndexError) as e:
                print(f"Error: {e}")
                
        elif choice == '4':
            month= input("Enter month (YYYY-MM): ").strip()
            report = monthly_report(expenses, month)
            if not report:
                print("No expenses found for this month.")
            else:
                print(f"\nMonthly report for {month}:")
                for category, total in report["category_totals"].items():
                    print(f"{category}: ${total:.2f}")
                print(f"Highest Spending Day: {report['highest_day']} - ${report['highest_day_total']:.2f}")
                print(f"Average Daily Spending: ${report['average_spending']:.2f}")
                export_choice = input("Do you want to export this report to CSV? (yes/no): ").strip().lower()
                if export_choice == 'yes':
                    filename = export_monthly_report_csv(report, month)
                    print(f"Report exported to {filename}")
                    
        elif choice == '5':
            print("Exiting the program.")
            break
        
        else:
            print("Invalid choice. Please try again.")
            
if __name__ == "__main__": 
    main()