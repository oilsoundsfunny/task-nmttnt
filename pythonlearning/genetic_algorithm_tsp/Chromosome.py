import math


class Node:
    def __init__(self, id, x, y):
        self.x = float(x)
        self.y = float(y)
        self.id = int(id)


# Filled in by load_dataset(); Chromosome reads `matrix` at construction time.
dataset = []
N = 0
matrix = []


def create_distance_matrix(node_list):
    """Full n x n matrix indexed by (node.id - 1); node ids must be 1..n."""
    n = len(node_list)
    matrix = [[0 for _ in range(n)] for _ in range(n)]

    for a in node_list:
        for b in node_list:
            matrix[a.id - 1][b.id - 1] = math.sqrt(
                pow((a.x - b.x), 2) + pow((a.y - b.y), 2)
            )
    return matrix


def load_dataset(file_name):
    """Read nodes ("id x y" per line) from file_name, build the distance
    matrix, and return the node list."""
    global dataset, N, matrix

    nodes = []
    with open(file_name, "r") as f:
        for line in f:
            parts = line.split()
            # skip blank lines and any non-node lines (e.g. TSPLIB headers/EOF)
            if len(parts) < 3 or not parts[0].isdigit():
                continue
            nodes.append(Node(id=parts[0], x=parts[1], y=parts[2]))

    dataset = nodes
    N = len(nodes)
    matrix = create_distance_matrix(nodes)
    return nodes


class Chromosome:
    def __init__(self, node_list):
        self.chromosome = node_list

        chr_representation = []
        for i in range(0, len(node_list)):
            chr_representation.append(self.chromosome[i].id)
        self.chr_representation = chr_representation

        # closed tour (start ... start): sum every edge, including first and last
        distance = 0
        for j in range(0, len(self.chr_representation) - 1):
            distance += matrix[self.chr_representation[j]-1][self.chr_representation[j + 1]-1]
        self.cost = distance

        self.fitness_value = 1 / self.cost
