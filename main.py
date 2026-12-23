import os
from budget import set_monthly_budget
from expense import add_expense, update_expense, view_expense
from income import add_income, view_monthly_report
from login import login

def display_menu():
 
    
    print("\nPERSONAL EXPENSE TRACKER ")
    print("1.Add Income")
    print("2.Add Expense")
    print("3.view Expense")
    print("4.Update Expense")
    print("5.view monthly reports")
    print("6.Set Monthly Budjet")
    print("7.Exit")

 

def main():
 if login():
    while True :
        display_menu()
        choice = input("Enter Your Choice :")

        if choice == "1":
            print("Add Income Selected")
            add_income()
        elif choice =="2":
            print("Add Expense Selected")
            add_expense()
        elif choice =="3":
            print("View Expense selected")
            view_expense()
        elif  choice =="4":
            print("Update Expense Selected")
            update_expense()
        elif choice =="5":
            print("Monthly Report Selected")
            view_monthly_report()
        elif choice =="6":
            print("Set Monthly budjet Selected")
            set_monthly_budget()
        elif choice =="7":
            print("Exiting")
            print("Thank You for using Expense Tracker")
            break
    else:
     print("Invalid Choice. Please try again.")

 else:
    print("application closed")
if __name__ == "__main__":
    main()