#Implementing Warshall's Algorithm for Transitive Closure
def warshall_transitive_closure(graph):
    """
    Warshall’s Algorithm for Transitive Closure
    Input:  graph - adjacency matrix (list of lists)
    Output: closure - transitive closure matrix
    """
    n = len(graph)
    
    # Step 1️⃣: Initialize closure as a copy of the original graph
    closure = [row[:] for row in graph]

    # Step 2️⃣: Apply Warshall’s logic
    for k in range(n):            # include vertex k as intermediate
        for i in range(n):        # for every source
            for j in range(n):    # for every destination
                closure[i][j] = closure[i][j] or (closure[i][k] and closure[k][j])

    return closure
graph = [
    [1, 1, 0, 0],
    [0, 1, 1, 0],
    [0, 0, 1, 1],
    [0, 0, 0, 1]
]
    
closure = warshall_transitive_closure(graph)

print("Transitive Closure Matrix:")
for row in closure:
    print(row)
