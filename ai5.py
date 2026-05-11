def is_safe(node, graph, color, c):
    for neighbor in range(len(graph)):
        if graph[node][neighbor] == 1 and color[neighbor] == c:
            return False
    return True
def solve(node, graph, m, color):
    if node == len(graph):
        return True
    for c in range(1, m + 1):
        if is_safe(node, graph, color, c):
            color[node] = c
            if solve(node + 1, graph, m, color):
                return True
            color[node] = 0
    return False
def main():
    n = int(input("Enter number of nodes: "))
    m = int(input("Enter number of colors: "))
    print("Enter adjacency matrix:")
    graph = []
    for i in range(n):
        graph.append(list(map(int, input().split())))
    color = [0] * n
    if solve(0, graph, m, color):
        print("Solution (node:color):")
        for i in range(n):
            print(f"{i} -> {color[i]}")
    else:
        print("No solution")
if __name__ == "__main__":
    main()

