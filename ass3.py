import heapq 
def prim_mst(V, edges, start): 
    # Create adjacency list 
    graph = {i: [] for i in range(V)} 
    for u, v, w in edges: 
        graph[u].append((v, w)) 
        graph[v].append((u, w))  # undirected graph 
    visited = set() 
    mst = [] 
    total_weight = 0 
    # Min heap: (weight, current_vertex, parent) 
    min_heap = [(0, start, -1)] 
    while min_heap and len(visited) < V: 
        weight, current, parent = heapq.heappop(min_heap) 
        if current in visited: 
            continue 
        visited.add(current) 
        total_weight += weight 
        if parent != -1: 
            mst.append((parent, current, weight)) 
        for neighbor, w in graph[current]: 
            if neighbor not in visited: 
                heapq.heappush(min_heap, (w, neighbor, current)) 
    return mst, total_weight 
 
V = int(input("Enter number of vertices: ")) 
E = int(input("Enter number of edges: ")) 
edges = [] 
print("Enter edges (u v weight):") 
for _ in range(E): 
    u, v, w = map(int, input().split()) 
edges.append((u, v, w)) 
start = int(input("Enter star ng vertex: ")) 
mst, total_weight = prim_mst(V, edges, start) 
print("\nEdges in Minimum Spanning Tree:") 
for u, v, w in mst: 
    print(f"{u} - {v} : {w}") 
print("Total weight of MST:", total_weight) 