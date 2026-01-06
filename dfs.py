# Graph represented as a dictionary
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

# --- 1. Recursive Implementation ---
def dfs_recursive(graph, node, visited=None):
    if visited is None:
        visited = set()
    
    visited.add(node)
    print(node, end=' ')  # Process the node
    
    for neighbour in graph[node]:
        if neighbour not in visited:
            dfs_recursive(graph, neighbour, visited)

# --- 2. Iterative Implementation (using Stack) ---
def dfs_iterative(graph, start_node):
    visited = set()
    stack = [start_node]
    
    while stack:
        node = stack.pop()  # Pop from the end (Stack behavior)
        if node not in visited:
            print(node, end=' ')
            visited.add(node)
            # Add neighbors to stack (reversed to maintain order typically seen in recursion)
            stack.extend(reversed(graph[node]))

print("DFS Output using recursive:")
dfs_recursive(graph, 'A')
print("DFS using iterative")
dfs_iterative(graph,'A')