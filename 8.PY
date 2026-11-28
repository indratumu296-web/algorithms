
# Travelling Salesman Problem
# Using Recursion and Backtracking

cities = ['A', 'B', 'C', 'D']

# Distance matrix
distance = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

n = len(cities)

visited = [False] * n

visited[0] = True

minimum_cost = float('inf')
best_path = []


def tsp(current, count, cost, path):

    global minimum_cost, best_path

    # All cities visited
    if count == n:

        total_cost = cost + distance[current][0]

        if total_cost < minimum_cost:

            minimum_cost = total_cost

            best_path = path + [0]

        return

    # Visit remaining cities
    for next_city in range(n):

        if not visited[next_city]:

            visited[next_city] = True

            tsp(
                next_city,
                count + 1,
                cost + distance[current][next_city],
                path + [next_city]
            )

            # Backtracking
            visited[next_city] = False


# Start from city A
tsp(0, 1, 0, [0])


# Display result
print("Optimal Tour:")

for city in best_path:
    print(cities[city], end=" ")

print("\nMinimum Travelling Cost:", minimum_cost)
