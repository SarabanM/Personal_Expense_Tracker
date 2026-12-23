from expense import expenses

budgets={}

def set_monthly_budget():
    budget = float(input("Enter your budget:"))
    month =input("Enter The month(mm-yyyy):")

    budgets[month] = budget
    total_expense = 0
    for expense in expenses:
        if expense['date'][3:] == month:
            total_expense +=expense['amount']
    remaining_budget = budget - total_expense
    print("\n########## Budget Summary ########")
    print("month :",month)
    print("Budget:",budget)
    print("Total Expense:",total_expense)
    print("Remaining Budget:",remaining_budget) 

    if remaining_budget >=0:
        print("Remaining buget :",remaining_budget)
    else:
        print("You have exceeded your budget by:", abs(remaining_budget))



