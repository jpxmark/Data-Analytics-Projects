# STOCK PRICE SIMULATOR v3

# Import random 
import random

def percent_change(start, end):
    return (end - start) / start * 100

def get_multiplier():
    daily_move = random.randint(-5, 5)
    daily_percent = (daily_move / 100) + 1
    return daily_percent

starting_price = float(input("Starting price: "))
number_days = int(input("How many days? "))

# Starting values
stock_price_today = starting_price
highest_price = starting_price
lowest_price = starting_price

# Variables
up_days_count = 0
down_days_count = 0
high_day = 0
low_day = 0

# Loop for (user_input) days
for daily_price_mvmnt in range(1, number_days + 1):
    daily_percent = get_multiplier()
    stock_price_today = stock_price_today * daily_percent

    if daily_percent > 1:
        arrow = "↑"
        up_days_count += 1
    elif daily_percent < 1:
        arrow = "↓"
        down_days_count += 1
    else: 
        arrow = "-"
    
    print("Day " + str(daily_price_mvmnt) + ": $" 
        + str(round(stock_price_today, 2)) + " " + arrow)

    if stock_price_today > highest_price:
        highest_price = stock_price_today
        high_day = daily_price_mvmnt

    if stock_price_today < lowest_price:
        lowest_price = stock_price_today
        low_day = daily_price_mvmnt

    final_price = stock_price_today

total_percent_change = percent_change(starting_price, final_price)
        
print("Stock price: $" + str(round(final_price, 2)))

print("Highest price: $" + str(round(highest_price, 2)) + 
      " (Day " + str(high_day) + ")")
print("Lowest price: $" + str(round(lowest_price, 2)) + 
      " (Day " + str(low_day) + ")")

print("Total percent change: " + str(round(total_percent_change, 2)) + "%")
print("Total Up / Down days || " + "Up: " + str(up_days_count) +
    " Down: " + str(down_days_count))


# CHANGELOG v3

# Changes from v1:
# - Days start at 1, counts up and down days
# - Daily up and down arrows, total % change
# - Shows days for highest/lowest prices

# Changes from v2:
# - Daily move and total % changes turned into functions