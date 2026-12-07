import math
import typing
from networkx.algorithms.connectivity.edge_augmentation import complement_edges
import numpy as np
import networkx as nx

type Nodes = list[tuple[str, str]]
type Coords = list[dict[str, tuple[int, int]]]
type Input = list[str] | list[typing.LiteralString]

def input_day06() -> list[str]:
	with open('input06.txt') as file:
		return file.read().strip().splitlines()

def detect_nodes(lines: Input) -> Nodes:
	nodes = list()
	for item in lines:
		shards = item.split('-')
		nodeA  = shards[0]
		chunks = shards[1].split(',')
		for nodeB in chunks:
			node = (nodeA, nodeB)
			nodes.append(node)
	return nodes

def solve_day06_part1(lines: Input):
	nodes = detect_nodes(lines)
	graph = nx.Graph(nodes)
	print('Center:', nx.center(graph, usebounds=True))

def solve_day06_part2(lines: Input, coords: Coords, node: str):
	nodes = detect_nodes(lines)
	graph = nx.Graph(nodes)

	n_cols = math.isqrt(len(graph))
	grid = nx.grid_2d_graph(n_cols, n_cols)

	matcher = nx.isomorphism.GraphMatcher(graph, grid)
	matcher = next(matcher.isomorphisms_iter())

	n_cols = len(coords)
	A = np.zeros(shape=(n_cols, 3), dtype=np.float32)
	b = np.zeros(shape=(n_cols, 2), dtype=np.float32)

	for index, item in enumerate(coords):
		for id, coord in item.items():
			A[index, :] = [*matcher[id], 1]
			b[index, :] = [*coord]

	coeffs = np.linalg.lstsq(A, b)[0]

	matrix = np.zeros(shape=(1, 3), dtype=np.float32)
	matrix[0, :] = [*matcher[node], 1]
	print('Coords:', matrix @ coeffs)

def test_day06_part1():
	test = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""\
	.strip() \
	.splitlines()

	print('test_day06_part1')
	solve_day06_part1(test)
	solve_day06_part1(input_day06())
	print()

def test_day06_part2():
	test = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""\
	.strip() \
	.splitlines()

	node1, node2 = '7', '2026'
	coords1 = [{'1': (11, 20)}, {'2': (10, 22)}, {'3': (12, 20)}]
	coords2 = [{'1': (47, 30)}, {'2': (29, 59)}, {'3': (56, 35)}]

	print('test_day06_part2')
	solve_day06_part2(test, coords1, node1)
	solve_day06_part2(input_day06(), coords2, node2)

if __name__ == '__main__':
	test_day06_part1()
	test_day06_part2()
