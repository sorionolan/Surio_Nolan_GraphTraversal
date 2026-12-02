from collections import deque


class Graph:
    """Undirected graph stored as an adjacency list."""

    # ---------- Part 2: Build the Graph class ----------

    # Step 1 + Step 2: store V and build one fresh neighbor list per vertex.
    def __init__(self, V):
        self._V = V
        # A list comprehension creates a NEW list for each vertex.
        # ([[]] * V would make every vertex share the same list - the common bug.)
        self._adj = [[] for _ in range(V)]

    # Step 3: add an undirected edge between u and v.
    def add_edge(self, u, v):
        self._adj[u].append(v)
        self._adj[v].append(u)  # remove this line to make the graph directed

    # Step 4: helper that returns the neighbor list of u.
    def neighbors(self, u):
        return self._adj[u]

    # Test A: print one line per vertex.
    def print_adjacency_list(self):
        for u in range(self._V):
            print(f"{u}: {self._adj[u]}")

    # ---------- Part 3: Recursive DFS ----------

    # Step 1: create the visited array, then start the recursion.
    def dfs_from(self, start):
        visited = [False] * self._V
        self._dfs_helper(start, visited)
        print()

    # Step 2: private recursive helper.
    def _dfs_helper(self, u, visited):
        visited[u] = True              # 1. mark visited
        print(u, end=" ")              # 2. print right away
        for v in self.neighbors(u):    # 3. neighbors in stored order
            if not visited[v]:         # 4. recurse on unvisited ones
                self._dfs_helper(v, visited)
        # 5. returning = backtracking (the call stack does it)

    # ---------- Part 4: Iterative DFS ----------

    # Step 1: visited array and an empty stack, push the start vertex.
    def dfs_iterative(self, start):
        visited = [False] * self._V
        stack = [start]

        # Step 2: loop while the stack is not empty.
        while stack:
            u = stack.pop()            # 1. pop top
            if visited[u]:             # 2. already visited -> skip
                continue
            visited[u] = True          # 3. mark and print
            print(u, end=" ")

            # Step 3: push order. I chose REVERSE order so the smallest
            # neighbor ends up on top and is popped first. This matches the
            # recursive DFS visit order.
            for v in reversed(self.neighbors(u)):   # 4. push unvisited neighbors
                if not visited[v]:
                    stack.append(v)
        print()

    # ---------- Part 5: BFS ----------

    def bfs(self, start):
        # Step 1: visited, distance (-1), parent (-1).
        visited = [False] * self._V
        distance = [-1] * self._V
        parent = [-1] * self._V

        # Step 2: set up the start vertex and the queue.
        visited[start] = True
        distance[start] = 0
        queue = deque([start])

        # Step 3: loop while the queue is not empty.
        while queue:
            u = queue.popleft()        # 1. remove front vertex and print it
            print(u, end=" ")
            for v in self.neighbors(u):    # 2. each neighbor
                if not visited[v]:
                    # Step 4: mark visited when ENQUEUED, never later,
                    # so a vertex can't be added to the queue twice.
                    visited[v] = True
                    distance[v] = distance[u] + 1
                    parent[v] = u
                    queue.append(v)
        print()
        print("distance:", distance)
        print("parent:  ", parent)


# ---------- Part 2, Step 5: main builds the target graph ----------
if __name__ == "__main__":
    # PLACEHOLDER graph: replace these edges with the target graph from Part 1.
    g = Graph(7)
    g.add_edge(0, 1)
    g.add_edge(0, 2)
    g.add_edge(1, 3)
    g.add_edge(2, 3)
    g.add_edge(3, 4)
    g.add_edge(4, 5)
    # vertex 6 is isolated

    print("Test A - adjacency list:")
    g.print_adjacency_list()

    print("\nRecursive DFS from 0:")
    g.dfs_from(0)
    # Part 3, Step 4: comment out "visited[u] = True" in _dfs_helper and run.
    # You get a RecursionError (Python's version of infinite recursion).
    # Then restore the line.

    print("\nIterative DFS from 0:")
    g.dfs_iterative(0)

    print("\nBFS from 0:")
    g.bfs(0)
