import time
import matplotlib.pyplot as plt

# Generate uniformly distributed sorted array
def generate_array(n):
    return list(range(1, n + 1))  # Uniform distribution

# Interpolation Search
def interpolation_search(arr, key):
    low = 0
    high = len(arr) - 1
    comparisons = 0

    while low <= high and key >= arr[low] and key <= arr[high]:
        comparisons += 1

        if arr[high] == arr[low]:
            if arr[low] == key:
                return low, comparisons
            return -1, comparisons

        # Interpolation formula
        pos = low + ((high - low) * (key - arr[low])) // (arr[high] - arr[low])

        if arr[pos] == key:
            return pos, comparisons
        elif arr[pos] < key:
            low = pos + 1
        else:
            high = pos - 1

    return -1, comparisons


# ---------------- MAIN PROGRAM ----------------

n = int(input("Enter number of elements: "))
arr = generate_array(n)

print("Generated Array:", arr)

key = int(input("Enter element to search: "))

start_time = time.time()
position, comparisons = interpolation_search(arr, key)
end_time = time.time()

execution_time = end_time - start_time

# Output results
if position != -1:
    print(f"Element found at position: {position}")
else:
    print("Element not found")

print(f"Number of comparisons: {comparisons}")
print(f"Execution time: {execution_time:.6f} seconds")

# Complexity
print("\nTime Complexity:")
print("Best Case: O(1)")
print("Average Case: O(log log n)")
print("Worst Case: O(n)")

print("\nSpace Complexity: O(1)")


# ----------- GRAPH PLOTTING -----------

sizes = [100, 500, 1000, 5000, 10000]
times = []

for size in sizes:
    arr = generate_array(size)
    key = arr[-1]  # worst/last case

    start = time.time()
    interpolation_search(arr, key)
    end = time.time()

    times.append(end - start)

# Plot
plt.plot(sizes, times, marker='o')
plt.xlabel("Input Size (n)")
plt.ylabel("Execution Time (seconds)")
plt.title("Interpolation Search Performance")
plt.grid()

plt.show()