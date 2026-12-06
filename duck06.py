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

if __name__ == '__main__':
	test_day06_part1()
