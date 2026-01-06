import time
import sys

def fractional_knapsack(weights, profits, capacity):
    n = len(profits)

    # Create list of items: (ratio, weight, profit)
    items = []
    for i in range(n):
        ratio = profits[i] / weights[i]
        items.append((ratio, weights[i], profits[i]))

    # Sort items by profit/weight ratio (descending)
    items.sort(reverse=True)

    total_profit = 0.0

    for ratio, weight, profit in items:
        if capacity >= weight:
            capacity -= weight
            total_profit += profit
        else:
            total_profit += ratio * capacity
            break

    return total_profit, items


# Input
weights = [40, 10, 20, 24]
profits = [280, 100, 120, 120]
capacity = 60

# -------- Time Complexity Measurement --------
start_time = time.time()

max_profit, items_used = fractional_knapsack(weights, profits, capacity)

end_time = time.time()
execution_time = end_time - start_time

# -------- Space Complexity Measurement --------
space_weights = sys.getsizeof(weights)
space_profits = sys.getsizeof(profits)
space_items = sys.getsizeof(items_used)

total_space = space_weights + space_profits + space_items

# Output
print("Maximum Profit:", max_profit)
print("Execution Time (seconds):", execution_time)
print("Estimated Space Used (bytes):", total_space)
