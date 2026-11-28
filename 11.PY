# Fractional Knapsack Problem

capacity = 50
weights = [10, 20, 30, 15, 25]
profits = [60, 100, 120, 75, 80]

items = []

# Store profit-to-weight ratio, weight, profit, and item number
for i in range(len(weights)):
    ratio = profits[i] / weights[i]
    items.append((ratio, weights[i], profits[i], i + 1))

# Arrange items in descending order of profit-to-weight ratio
items.sort(reverse=True)

remaining_capacity = capacity
total_profit = 0

print("Item\tWeight\tProfit\tFraction\tProfit Added")

for ratio, weight, profit, item_number in items:

    if remaining_capacity <= 0:
        break

    if weight <= remaining_capacity:
        fraction = 1.0
        profit_added = profit
        remaining_capacity -= weight
    else:
        fraction = remaining_capacity / weight
        profit_added = profit * fraction
        remaining_capacity = 0

    total_profit += profit_added

    print(
        f"{item_number}\t"
        f"{weight}\t"
        f"{profit}\t"
        f"{fraction:.2f}\t"
        f"{profit_added:.2f}"
    )

print(f"\nMaximum Profit: {total_profit:.2f}")
