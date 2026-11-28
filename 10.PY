
# Sum of Subsets Problem
# Using Backtracking

numbers = [3, 4, 5, 6, 7, 8]

target = 15

n = len(numbers)

selected = []
solutions = []


def sum_of_subsets(index, current_sum):

    # Target sum reached
    if current_sum == target:

        solutions.append(selected.copy())
        return

    # Stop if all elements are checked
    if index == n:
        return

    # Stop if sum exceeds target
    if current_sum > target:
        return

    # Select current element
    selected.append(numbers[index])

    sum_of_subsets(
        index + 1,
        current_sum + numbers[index]
    )

    # Backtracking: remove current element
    selected.pop()

    # Reject current element
    sum_of_subsets(
        index + 1,
        current_sum
    )


# Start searching
sum_of_subsets(0, 0)


# Display results
print("Given Set:", numbers)

print("Target Sum:", target)

print("\nSubsets whose sum equals 15:")

for subset in solutions:

    print(subset, "=", sum(subset))

print("\nTotal Number of Subsets:", len(solutions))
