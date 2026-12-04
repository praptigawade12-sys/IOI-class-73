def graphColoring(graph, m, n):

    colors = [0] * n

    def is_safe(node, color):
        for k in range(n):
            if graph[node][k] == 1 and colors[k] == color:
                return False
        return True

    def backtrack(node):
        if node == n:
            return True

        for color in range(1, m + 1):
            if is_safe(node, color):
                colors[node] = color

                if backtrack(node + 1):
                    return True

                colors[node] = 0

        return False

    return backtrack(0)