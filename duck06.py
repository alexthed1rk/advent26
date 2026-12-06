import math
import numpy as np
import networkx as nx

def input_day06():
	with open('input06.txt') as file:
		return file.read().strip().splitlines()

def make_nodes(lines):
	nodes = list()
	for line in lines:
		chunks = line.split('-')
		nodeA = chunks[0]
		for nodeB in chunks[1].split(','):
			nodes.append((nodeA, nodeB))
	return nodes

def solve_day06_part1(lines):
	nodes = make_nodes(lines)
	graph = nx.Graph(nodes)
	print('Center:', nx.center(graph, usebounds=True))

def solve_day06_part2(lines, positions, node):
	nodes = make_nodes(lines)
	graph = nx.Graph(nodes)
	n_cols = math.isqrt(len(graph))

	grid = nx.grid_2d_graph(n_cols, n_cols)
	matcher = nx.isomorphism.GraphMatcher(graph, grid)
	matcher = next(matcher.isomorphisms_iter())

	A = list()
	b = list()
	for key in positions.keys():
		A.append([*matcher[key], 1])
		b.append([*positions[key]])

	A = np.array(A, dtype=np.float32)
	b = np.array(b, dtype=np.float32)
	x = np.linalg.lstsq(A, b)[0]

	coords = np.array([*matcher[node], 1]) @ x
	print('Coords:', coords)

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
	positions1 = {'1': (11, 20), '2': (10, 22), '3': (12, 20)}
	positions2 = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}

	print('test_day06_part2')
	solve_day06_part2(test, positions1, node1)
	solve_day06_part2(input_day06(), positions2, node2)

if __name__ == '__main__':
	test_day06_part1()
	test_day06_part2()
