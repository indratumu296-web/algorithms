
# 0/1 Knapsack Problem

budget = 10000

investment = [2000, 3000, 4000, 5000, 1000]
profit = [3000, 4000, 5000, 6000, 1500]

n = len(investment)

# Create DP table
dp = []

for i in range(n + 1):
    dp.append([0] * (budget + 1))


# Fill DP table
for i in range(1, n + 1):

    for w in range(budget + 1):

        if investment[i - 1] <= w:

            include = (
                profit[i - 1] +
                dp[i - 1][w - investment[i - 1]]
            )

            exclude = dp[i - 1][w]

            dp[i][w] = max(include, exclude)

        else:

            dp[i][w] = dp[i - 1][w]


# Maximum profit
print("Maximum Profit:", dp[n][budget])


# Find selected projects
w = budget
selected = []

for i in range(n, 0, -1):

    if dp[i][w] != dp[i - 1][w]:

        selected.append(i)

        w -= investment[i - 1]


selected.reverse()

print("\nSelected Projects:")

total_investment = 0

for i in selected:

    print(
        "P", i,
        "Investment:", investment[i - 1],
        "Profit:", profit[i - 1]
    )

    total_investment += investment[i - 1]


print("\nTotal Investment:", total_investment)
print("Total Profit:", dp[n][budget])
