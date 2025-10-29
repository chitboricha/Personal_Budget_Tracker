# income = float(input("Enter your monthly income: "))

# rent = float(input("Enter your Rent: "))
# food = float(input("Enter your Food expense: "))
# entertainment = float(input("Enter your Entertainment expense: "))

# total_expenses = rent + food + entertainment
# money_left = income - total_expenses

# print("\nTotal Expenses:", total_expenses)
# print("Money Left:", money_left)


# Step 1: Collect Information

# Ask for monthly income
income = float(input("Enter your monthly income: "))

# Create a dictionary to store expenses
expenses = {}

# Ask for expense categories and amounts
expenses["Rent"] = float(input("Enter your Rent: "))
expenses["Food"] = float(input("Enter your Food expense: "))
expenses["Entertainment"] = float(input("Enter your Entertainment expense: "))

# Show collected data
print("\n------ Your Budget Data ------")
print("Income:", income)
print("Expenses:", expenses)

# Step 2: Calculations
total_expenses = sum(expenses.values())
money_left = income - total_expenses   

# Step 3: Show Results
print("\n------ Budget Summary ------")
print("Income: $", income)
print("Total Expenses: $", total_expenses)
print("Money Left: $", money_left)

# Calculate and show percentages
print("\nExpense Breakdown:")
for category, amount in expenses.items():
    percent = (amount / income) * 100
    print(category, "is", round(percent, 2), "% of your income")