
# Get monthly budget
budget = float(input("Enter your monthly budget: "))

# Create an empty dictionary
expenses_by_category = {}

choice = "yes"

# Add multiple expenses
while choice == "yes":

    amount = float(input("Enter expense amount: "))
    category = input("Enter expense category: ").title()

    # Add or update category expenses
    if category in expenses_by_category:
        expenses_by_category[category] += amount
    else:
        expenses_by_category[category] = amount

    choice = input("Do you want to add another expense? (yes/no): ").lower()

# Display category-wise expenses
print("\n----- Category-wise Expenses -----")

for category, amount in expenses_by_category.items():
    print(f"{category}: ₹{amount}")

# Calculate total expenses
total = sum(expenses_by_category.values())

# Calculate remaining balance
balance = budget - total

# Display expense summary
print("\n----- Expense Summary -----")
print("Monthly Budget:", budget)
print("Number of Categories:", len(expenses_by_category))
print("Total Expenses:", total)
print("Remaining Balance:", balance)

# Check budget status
if balance < 0:
    print("Warning! You exceeded your budget.")
else:
    print("You are within your budget.")
