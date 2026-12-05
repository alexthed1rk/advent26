def input_day05():
	with open('input05.txt') as file:
		return file.read().rstrip()

def solve_day05_part1(commands):
	print(commands)

def test_day05_part1():
	test = '[9] [*9] [/2] [1->9] [oct] [bksp]'
	solve_day05_part1(test)

if __name__ == '__main__':
	test_day05_part1()
