 
def create_graph(): 
    graph = {} 
    vertices = int(input("Enter number of vertices: ")) 
    for i in range(vertices): 
        node = input(f"Enter vertex {i+1}: ") 
        neighbors = input(f"Enter neighbors of {node}: ").split() 
        graph[node] = neighbors 
    return graph 
def dfs(graph, node, visited=None): 
    if visited is None: 
        visited = set() 
    visited.add(node) 
    print(node, end=" ") 
    for neighbor in graph[node]: 
        if neighbor not in visited: 
            dfs(graph, neighbor, visited) 
    return visited 
def bfs(graph, start): 
    visited = set() 
    queue = deque() 
    visited.add(start) 
    queue.append(start) 
    while queue: 
        node = queue.popleft() 
        print(node, end=" ") 
        for neighbor in graph[node]: 
            if neighbor not in visited: 
                visited.add(neighbor) 
                queue.append(neighbor) 
graph = create_graph() 
start_node = input("Enter start ng node: ") 
print("\nDFS Traversal:") 
dfs(graph, start_node) 
print("\nBFS Traversal:") 
bfs(graph, start_node)