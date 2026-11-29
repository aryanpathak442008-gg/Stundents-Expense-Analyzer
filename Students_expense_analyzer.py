print("         STUDENT EXPENSE ANALYZER         ")

budget = float(input("Enter your monthly budget (Rs.): "))

spending = {"Food": 0,"Travel": 0,"Books": 0,"Entertainment": 0,"Shopping": 0,"Other": 0}

while True:
    print("\n1. Add expense")
    print("2. Show summary")
    print("3. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nCategories: Food, Travel, Books, Entertainment, Shopping, Other")
        category = input("Enter category: ")

        if category in spending:
            amount = float(input("Enter amount spent (Rs.): "))
            spending[category] = spending[category] + amount
            print("Expense added!")
        else:
            print("Invalid category. Please type it exactly as shown.")

    elif choice == "2":
        
        total = 0
        for category in spending:
            total = total + spending[category]

        print("\n    SUMMARY    ")
        for category in spending:
            print(category, ": Rs.", spending[category])

        print("\nTotal spent: Rs.", total)
        print("Budget: Rs.", budget)

        
        if total > budget:
            print("You are OVER budget by Rs.", total - budget)
        else:
            print("You are within budget. Remaining: Rs.", budget - total)

       
        highest_category = "Food"
        highest_amount = 0
        for category in spending:
            if spending[category] > highest_amount:
                highest_amount = spending[category]
                highest_category = category

        if total > 0:
            print("Highest spending category:", highest_category, "(Rs.", highest_amount, ")")

    elif choice == "3":
        print("Thank you! Spend wisely.")
        break

    else:
        print("Invalid choice. Try again.")