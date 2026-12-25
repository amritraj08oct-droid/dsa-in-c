#include <stdio.h>

#define V 6

/* Breadth-first search (BFS) visits reachable vertices level by level.
   The queue stores vertices waiting to be explored.
   Mark each vertex when enqueuing it, so cycles cannot add it twice.

   Example input: 0
   Expected output: BFS traversal: 0 1 2 3 4
   Vertex 5 is isolated and is not reachable from vertex 0.

   Time: O(V^2) for an adjacency matrix.
   Auxiliary space: O(V) for the queue and visited array. */
void bfs(int graph[V][V], int start) {
    int visited[V] = {0};
    int queue[V];
    int front = 0, rear = 0;

    visited[start] = 1;
    queue[rear++] = start;

    printf("BFS traversal:");
    while (front < rear) {
        int vertex = queue[front++];
        printf(" %d", vertex);

        for (int neighbor = 0; neighbor < V; neighbor++) {
            if (graph[vertex][neighbor] && !visited[neighbor]) {
                visited[neighbor] = 1;
                queue[rear++] = neighbor;
            }
        }
    }
    printf("\n");
}

int main(void) {
    int graph[V][V] = {
        {0, 1, 1, 0, 0, 0},
        {1, 0, 0, 1, 0, 0},
        {1, 0, 0, 0, 1, 0},
        {0, 1, 0, 0, 1, 0},
        {0, 0, 1, 1, 0, 0},
        {0, 0, 0, 0, 0, 0}
    };
    int start;

    printf("Enter starting vertex (0-%d): ", V - 1);
    if (scanf("%d", &start) != 1 || start < 0 || start >= V) {
        printf("Invalid starting vertex.\n");
        return 0;
    }

    bfs(graph, start);
    return 0;
}
