

expenses=[]

def add_expense():
    name = input("Enter the expense name: ")
    amount = float(input("Enter the expense amount:"))
    category = input("Enter the category:")
    date = input("Enter the date (dd/mm/yyyy): ")

    expense = {
        "name": name,
        "amount": amount,
        "category": category,
        "date": date
}
    expenses.append(expense) 
    print("Expense added successfully!")
    view_expense()


def view_expense():

    print("\n======= VIEW EXPENSES =======")
    if not expenses:
        print("No expenses recorded.")
        
        return

    for index ,expense in enumerate(expenses, start=1):
          print("\nExpense ID:",index)
          print("Name:", expense['name'])
          print("Amount:", expense['amount'])
          print("Category:", expense['category'])
          print("Date:", expense['date'])


def update_expense():

    if not expenses:
        print("no Expense Found")
        return
    exp_id = int(input("\nEnter Expense ID:"))
    if exp_id < 1 or exp_id > len(expenses):
        print("Invalid ID")
        return
    expense = expenses[exp_id-1]

    print ("\n -----Update Expense-----")
    print("1. Update Name") 
    print("2. Update Amount")   
    print("3. Update Category")
    print("4. Update Date")
    print("5. Exit")
    print("\n========================")
    choice = input("Enter Your Choice:")
    print("\n========================")

    if choice =="1":
      
      new_name =input("Enter the name:")
      expense["name"] = new_name
      print("\n Nmae updated")
         
    elif choice =="2":
      
      new_amount = float(input("Enter the amount:"))
      expense['amount'] = new_amount
      print("\n Nmae updated")

    elif choice =="3":
      
      new_category = input("Enter the category:")
      expense['category'] = new_category
      print("\n Category updated")

    elif choice =="4":
      
      new_date = input("Enter the date (dd/mm/yyyy):")
      expense['date'] = new_date

    elif choice =="5":
     print("Exiting Update Expense")

    else:
     print("Invalid Choice")




