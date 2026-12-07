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

def solve_day07_part1(commands):
	symbols = detect_symbols(commands)
	print(symbols)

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
