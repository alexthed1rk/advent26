def input_day07():
	with open('input07.txt') as file:
		return file.read().strip().splitlines()

def solve_day07_part1(commands):
	for command in commands:
		print(command)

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
