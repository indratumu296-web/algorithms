
# Dijkstra's Algorithm

import heapq

graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('A', 4), ('C', 1), ('D', 5)],
    'C': [('A', 2), ('B', 1), ('D', 8), ('E', 10)],
    'D': [('B', 5), ('C', 8), ('E', 2), ('F', 6)],
    'E': [('C', 10), ('D', 2), ('F', 3)],
    'F': [('D', 6), ('E', 3)]
}

# Initialize distances
distance = {}

for vertex in graph:
    distance[vertex] = float('inf')

distance['A'] = 0

# Priority queue
pq = [(0, 'A')]

visited = set()

while pq:

    current_distance, current = heapq.heappop(pq)

    if current in visited:
        continue

    visited.add(current)

    for neighbor, weight in graph[current]:

        new_distance = current_distance + weight

        if new_distance < distance[neighbor]:

            distance[neighbor] = new_distance

            heapq.heappush(
                pq, (new_distance, neighbor)
            )

# Display shortest distances
print("Shortest Distances from A:")

for vertex in graph:
    print("A to", vertex, "=", distance[vertex])
