
# Huffman Coding Algorithm

import heapq

# Node class
class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq


# Character frequencies
frequency = {
    'A': 5,
    'B': 9,
    'C': 12,
    'D': 13,
    'E': 16,
    'F': 45
}

# Create a minimum heap
heap = []

for char, freq in frequency.items():
    heapq.heappush(heap, Node(char, freq))

# Build Huffman Tree
while len(heap) > 1:

    left = heapq.heappop(heap)
    right = heapq.heappop(heap)

    new_node = Node(None, left.freq + right.freq)

    new_node.left = left
    new_node.right = right

    heapq.heappush(heap, new_node)


# Generate Huffman codes
codes = {}

def generate_codes(root, code):

    if root is None:
        return

    if root.char is not None:
        codes[root.char] = code
        return

    generate_codes(root.left, code + "0")
    generate_codes(root.right, code + "1")


root = heap[0]

generate_codes(root, "")

# Display codes
print("Character\tFrequency\tHuffman Code")

total_bits = 0

for char in frequency:

    code = codes[char]

    print(char, "\t\t", frequency[char], "\t\t", code)

    total_bits += frequency[char] * len(code)

print("\nTotal Bits Required:", total_bits)
