
# Bellman-Ford Algorithm

vertices = ['A', 'B', 'C', 'D', 'E']

edges = [
    ('A', 'B', 6),
    ('A', 'C', 7),
    ('B', 'C', 8),
    ('B', 'D', 5),
    ('B', 'E', -4),
    ('C', 'D', -3),
    ('C', 'E', 9),
    ('D', 'B', -2),
    ('E', 'A', 2),
    ('E', 'D', 7)
]

# Initialize distances
distance = {}

for vertex in vertices:
    distance[vertex] = float('inf')

distance['A'] = 0

# Relax all edges V-1 times
for i in range(len(vertices) - 1):

    for u, v, weight in edges:

        if distance[u] != float('inf'):

            if distance[u] + weight < distance[v]:

                distance[v] = distance[u] + weight


# Check for negative-weight cycle
negative_cycle = False

for u, v, weight in edges:

    if distance[u] != float('inf'):

        if distance[u] + weight < distance[v]:

            negative_cycle = True
            break


# Display result
if negative_cycle:

    print("Negative Weight Cycle Exists!")

else:

    print("Shortest Distances from A:")

    for vertex in vertices:
        print("A to", vertex, "=", distance[vertex])
