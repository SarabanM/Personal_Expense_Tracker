from expense import expenses


incomes=[]

def add_income():
    amount = float(input("Enter the income amount: "))
    source = input("Enter the income source: ")
    date = input("Enter the date (dd/mm/yyy): ")
    
    income = {
        "amount": amount,
        "source": source,
        "date": date
    }
    incomes.append(income)
    print("Income added successfully!")
    print("Income Details:","\nAmount:", amount,"\nDate:", date,"\nSource:", source)        
    


def view_monthly_report():
    print("\n********* Monthly Report ******8")

    month = input("Enter month (MM-yyyy):")

    total_income =0
    total_expense =0

    for income in incomes:
        if income['date'][:3] == month:
         total_income += income["amount"]

    for expense in expenses:
        if expense['date'][:3] == month:
         total_expense += expense["amount"]

    print("\n *********Balance*********")

    total_balance = total_income - total_expense
    print ("Your current Balance is for month :",month,"$",total_balance)