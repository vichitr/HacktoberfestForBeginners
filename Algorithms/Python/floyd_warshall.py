"""
Floyd-Warshall algorithm finds the shortest paths
between all pairs of vertices in a weighted graph.
Time Complexity: O(V^3)
"""

INF = float('inf')

def floyd_warshall(graph, vertices):
    dist = [[graph[i][j] for j in range(vertices)] for i in range(vertices)]

    for k in range(vertices):
        for i in range(vertices):
            for j in range(vertices):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    return dist


# Example usage
graph = [
    [0, 3, INF, 5],
    [2, 0, INF, 4],
    [INF, 1, 0, INF],
    [INF, INF, 2, 0]
]

vertices = 4
result = floyd_warshall(graph, vertices)

print("Shortest distance matrix:")
for row in result:
    print(row)
