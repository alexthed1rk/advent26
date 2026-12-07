def input_day07():
	with open('input07.txt') as file:
		return file.read().strip().splitlines()

def detect_symbols(commands):
	counter = 0
	locations = dict()
	for command in commands:
		shards = command.split()

		item = shards[0]
		if item not in locations:
			locations[item] = counter
			counter += 1

		if 'from' in shards:
			item = shards[-1]
			if item not in locations:
				locations[item] = counter
				counter += 1

		if 'between' in shards:
			item = shards[-1]
			if item not in locations:
				locations[item] = counter
				counter += 1

			item = shards[3]
			if item not in locations:
				locations[item] = counter
				counter += 1
	return locations

def define_system(commands, symbols):
	n_cols = len(symbols)
	zero = [0]*n_cols
	A = list()
	b = list()

	for command in commands:
		shards = command.split()
		print(shards)

		bi = [0, 0]
		Ai = zero.copy()
		itemA = shards[0]
		if 'at' in shards:
			Ai[symbols[itemA]] = 1
			itemB = shards[-1].split(',')
			bi = [int(itemB[0]), int(itemB[1])]

		A.append(Ai)
		b.append(bi)

	return A, b

def solve_day07_part1(commands):
	symbols = detect_symbols(commands)
	A, b = define_system(commands, symbols)

	for row in A:
		print(row)

	for row in b:
		print(row)

def test_day07_part1():
	test = """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""\
	.strip() \
	.splitlines()

	print('test_day07_part1')
	solve_day07_part1(test)
	# solve_day07_part1(input_day07())
	# print()

if __name__ == '__main__':
	test_day07_part1()
