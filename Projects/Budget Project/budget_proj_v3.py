# BUDGET CHECKER PROJECT v3

# Asking for the budget (a number)
budget = float(input("What's your budget? "))

# Asking how many expenses
num_expenses = int(input("How many expenses? "))

spent = 0

# Loop for expenses
for expense in range(num_expenses):
    cost = float(input("Expense amount: "))
    spent += cost

def budget_status(budget, spent):

    # Outcomes for under/over budget and 0 diff
    if budget > spent:
        budget_difference = budget - spent
        return "Under budget by $" + str(round(budget_difference, 2))
    elif budget < spent:
        budget_difference = spent - budget
        return "Over budget by $" + str(round(budget_difference, 2))
    else: 
        return "Right on budget!"

print(budget_status(budget, spent))


# CHANGELOG v3:

# - Under/over/ on budget changed to def function
