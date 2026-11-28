capacity = 50

weights = [10, 20, 30, 15, 25]
profits = [60, 100, 120, 75, 80]

items = []

for i in range(len(weights)):
    ratio = profits[i] / weights[i]
    items.append((ratio, weights[i], profits[i], i + 1))

items.sort(reverse=True)

total_profit = 0
selected = []

print("Item\tWeight\tProfit\tRatio\tFraction")

for ratio, weight, profit, item in items:

    if capacity >= weight:
        fraction = 1
        capacity -= weight

    else:
        fraction = capacity / weight
        capacity = 0

    earned_profit = profit * fraction
    total_profit += earned_profit

    selected.append((item, fraction))

    print(item, "\t", weight, "\t", profit,
          "\t", round(ratio, 2), "\t", round(fraction, 2))

    if capacity == 0:
        break

print("\nSelected Items:", selected)
print("Maximum Profit:", total_profit)
