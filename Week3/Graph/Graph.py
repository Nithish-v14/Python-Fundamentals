graph = {}

def add_edge(u, v):
    if u not in graph:
        graph[u] = []
    graph[u].append(v)

add_edge("A", "B")
add_edge("A", "C")
add_edge("B", "D")
add_edge("C", "D")

print(graph)