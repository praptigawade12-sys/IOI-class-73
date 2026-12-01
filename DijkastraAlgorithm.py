import sys

class Graph():
    def __init__(self,vertices):
        self.V = vertices
        self.graph = [[0 for column in range(vertices)] for row in range(vertices)]

    def printSol(self, dist, source):
        print("Vertex \t distance from sources")
        for node in range(self.V):
            print(node, '\t', dist[node])

    def minDist(self, dist, sptSet):
        min = sys.maxsize
        min_index = -1
        for u in range(self.V):
            if dist[u] < min and sptSet[u] == False:
                min = dist[u]
                min_index = u

        return min_index

    def dijkastra(self, src):
        dist = [sys.maxsize] * self.V
        dist[src] = 0
        sptSet = [False] * self.V

        for count in range(self.V):
            x = self.minDist(dist, sptSet)

            if x == -1:
                break

            sptSet[x] = True
            for y in range(self.V):
                if self.graph[x][y] > 0 and sptSet[y] == False and dist[y] > dist[x] + self.graph[x][y]:
                    dist[y] = dist[x] + self.graph[x][y]

        self.printSol(dist, src)

if __name__ == "__main__":
    g = Graph(9)
    g.graph = [[0,4,0,0,0,0,0,8,0],
               [4,0,8,0,0,0,0,11,0],
               [0,8,0,7,0,4,0,0,2],
               [0,0,7,0,0,14,0,0,0],
               [0,0,0,9,0,10,0,0,0],
               [0,0,4,14,10,0,2,0,0],
               [0,0,0,0,0,2,0,1,6],
               [8,11,0,0,0,0,1,0,7],
               [0,0,2,0,0,0,6,7,0]]
    g.dijkastra(0)