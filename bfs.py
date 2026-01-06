import collections

# Graph represented as a dictionary
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

def bfs(graph, root):
    visited = set()
    queue = collections.deque([root])
    visited.add(root)
    
    while queue:
        vertex = queue.popleft() # Dequeue from the front
        print(vertex, end=" ")   # Process the node
        
        for neighbour in graph[vertex]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)

print("BFS Output:")
bfs(graph, 'A')