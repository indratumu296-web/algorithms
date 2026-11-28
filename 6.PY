
# Floyd-Warshall Algorithm

INF = float('inf')

# Adjacency matrix
distance = [
    [0,   3,   INF, 7,   INF],
    [8,   0,   2,   INF, INF],
    [5,   INF, 0,   1,   INF],
    [2,   INF, INF, 0,   4],
    [INF, 1,   INF, INF, 0]
]

vertices = ['A', 'B', 'C', 'D', 'E']

n = len(vertices)

# Floyd-Warshall process
for k in range(n):

    for i in range(n):

        for j in range(n):

            if distance[i][k] != INF and distance[k][j] != INF:

                new_distance = distance[i][k] + distance[k][j]

                if new_distance < distance[i][j]:

                    distance[i][j] = new_distance


# Display final shortest distance matrix
print("Final Shortest Distance Matrix:\n")

print("   ", *vertices)

for i in range(n):

    print(vertices[i], end="  ")

    for j in range(n):

        if distance[i][j] == INF:
            print("INF", end="  ")

        else:
            print(distance[i][j], end="    ")

    print()


# Display shortest distance from A to E
print("\nShortest Distance from A to E:",
      distance[0][4])
