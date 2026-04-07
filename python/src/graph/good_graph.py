class WrongGraph:
    def __init__(self, n: int):
        self.ver_list = [] 
        self.edges = [[0] * n for _ in range(n)]  
        self.edges_sum = 0

    def insert_vertex(self, vertex):
        self.ver_list.append(vertex)

    def insert_edge(self, v1: int, v2: int, weight: int = 1):
        self.edges[v1][v2] = weight
        self.edges[v2][v1] = weight 
        self.edges_sum += 1

    def get_edges_sum(self):
        return self.edges_sum

    def get_vertex(self, index: int):
        return self.ver_list.pop(index)

    def get_weight(self, v1: int, v2: int):
        return self.edges[v1][v2]

    def print_graph(self):
        print("Vertices:", self.ver_list)
        print("Edges matrix:")
        for row in self.edges:
            print(row)


if __name__ == '__main__':
    g = WrongGraph(3)
    g.insert_vertex("A")
    g.insert_vertex("B")
    g.insert_vertex("C")
    g.insert_vertex("D") 
    g.insert_edge(0, 1, 5)
    g.insert_edge(1, 2, 3)
    g.insert_edge(2, 3, 1) 
    g.print_graph()