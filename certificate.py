# Pehle expenses list ko initialize zaroor kar lena loop ke bahar agar nahi kiya hai toh:
expenses = []

print("Welcome to Expense Tracker : kamao or kharchoo")

while True:
    print("\n====Menu====")
    print("1. Add expense")
    print("2. view all expense")
    print("3. view total spending")
    print("4. exit")
    
    choice = input("please Enter your choice :")
    
    # Yahan sirf "1" check hoga, koi extra input() nahi
    if choice == "1":
        date = input("Enter date jitna aapne ghar walo ko loota hai : ")
        category = input("enter category(food , travel , sports things , clothes ,etc) : ")
        description = input("enter description of expenses : ") # Spelling thik kar di
        amount = float(input("Enter amount: "))
        
        expense = {
            "date": date,
            "category": category,
            "description": description, # Dono jagah same spelling
            "amount": amount
        }
        expenses.append(expense)
        print("\n Done. Expenses is added successfully")
        
    elif choice == "2":
        if len(expenses) == 0:
            print("no expenses added. ghum nhi pa rha bachee")
        else:
            print("====All expense ====")
            count = 1
            for expense in expenses:
                # print statement ko readable format mein set kar diya hai
                print(f"kharcha number {count} -> Date: {expense['date']}, Category: {expense['category']}, Description: {expense['description']}, Amount: {expense['amount']}")
                count = count + 1
                
    elif choice == "3":
        total = 0
        for expense in expenses:
            total = total + expense["amount"]
        print(f"total spending is : {total}")
        
    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break
        
    else:
        print("invalid choice. please try again.")


