from multiprocessing import Pool, Manager

def get_unvisited(args):
    node, visited, graph = args
    return [nb for nb in graph.get(node, []) if nb not in visited]

def bfs(start, graph):
    manager = Manager()
    visited = manager.list([start])
    queue = [start]
    print("\nBFS:")
    while queue:
        print(*queue)
        with Pool() as p:
            results = p.map(get_unvisited, [(n, visited, graph) for n in queue])
        queue = []
        for neighbors in results:
            for node in neighbors:
                if node not in visited:
                    visited.append(node)
                    queue.append(node)

def dfs(start, graph):
    manager = Manager()
    visited = manager.list([start])
    stack = [start]
    print("\nDFS:")
    while stack:
        node = stack.pop()
        print(node)
        with Pool() as p:
            neighbors = p.map(get_unvisited, [(node, visited, graph)])[0]
        for nb in neighbors:
            if nb not in visited:
                visited.append(nb)
                stack.append(nb)

if __name__ == "__main__":
    n = int(input("Enter Nodes: "))
    graph = {i: list(map(int, input(f"Neighbors of {i}: ").split())) for i in range(n)}
    start = int(input("Start node: "))
    bfs(start, graph)
    dfs(start, graph)