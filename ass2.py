def a_star(graph, heuristic, start, goal): 
    open_list = [start] 
    closed_list = [] 
    g = {start: 0} 
    parent = {start: None} 
    while open_list: 
        current = open_list[0] 
        for node in open_list: 
            if g[node] + heuristic[node] < g[current] + heuristic[current]: 
                current = node 
        if current == goal: 
            path = [] 
            while current: 
                path.append(current) 
                current = parent[current] 
            return path[::-1] 
        open_list.remove(current) 
        closed_list.append(current) 
        # Check neighbors 
        for neighbor, cost in graph[current].items(): 
            if neighbor in closed_list: 
                continue 
            new_cost = g[current] + cost 
            if neighbor not in open_list: 
                open_list.append(neighbor) 
            elif new_cost >= g.get(neighbor, float('inf')): 
                continue 
            g[neighbor] = new_cost 
            parent[neighbor] = current 
    return None 
graph = {} 
n = int(input("Enter number of nodes: ")) 
for i in range(n): 
    node = input(f"Enter node {i+1}: ") 
    neighbors = {} 
    m = int(input(f"Enter number of neighbors of {node}: ")) 
    for j in range(m): 
        neighbor = input("Enter neighbor: ") 
        cost = int(input("Enter cost: ")) 
        neighbors[neighbor] = cost 
    graph[node] = neighbors 
heuristic = {} 
print("\nEnter heuris c values:") 
for node in graph: 
    heuristic[node] = int(input(f"h({node}) = ")) 
start = input("\nEnter start node: ") 
goal = input("Enter goal node: ") 
path = a_star(graph, heuristic, start, goal) 
if path: 
    print("Shortest Path:", path) 
else: 
    print("No path found") 