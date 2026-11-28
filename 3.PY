
# Prim's Algorithm

vertices = ['A', 'B', 'C', 'D', 'E', 'F']

edges = [
    ('A', 'B', 4),
    ('A', 'F', 5),
    ('A', 'E', 8),
    ('B', 'C', 3),
    ('B', 'D', 11),
    ('B', 'E', 7),
    ('C', 'D', 6),
    ('C', 'F', 9),
    ('D', 'E', 2),
    ('E', 'F', 10)
]

visited = ['A']
mst = []
total_cost = 0

# Repeat until all vertices are visited
while len(visited) < len(vertices):

    minimum = float('inf')
    selected_edge = None

    for u, v, weight in edges:

        if u in visited and v not in visited:

            if weight < minimum:
                minimum = weight
                selected_edge = (u, v, weight)

        elif v in visited and u not in visited:

            if weight < minimum:
                minimum = weight
                selected_edge = (v, u, weight)

    if selected_edge is None:
        break

    u, v, weight = selected_edge

    visited.append(v)
    mst.append((u, v, weight))

    total_cost += weight

# Display MST
print("Minimum Spanning Tree Edges:")

for u, v, weight in mst:
    print(u, "-", v, ":", weight)

print("\nTotal Minimum Cost:", total_cost)
