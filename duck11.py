
def input_day11():
	with open('input11.txt') as file:
		return file.read().strip().splitlines()

def solve_day11_part1(commands):
	score = 2026
	for command in commands:
		items = command.split(' ')
		run_command = True

		if 'if' in items:
			test1 = items[-2] == '<' and score < int(items[-1])
			test2 = items[-2] == '>' and score > int(items[-1])
			run_command = test1 or test2

		if run_command:
			if items[2] == 'acc':
				score = score + int(items[4])
			else:
				score = int(items[2]) - score

	print('Score:', score)

def solve_day11_part2(commands):
	scores = [[2026, 2026]]
	for command in reversed(commands):
		items = command.split(' ')

		if items[2] == 'acc':
			a0 = +1
			a1 = +1 * int(items[4])
		else:
			a0 = -1
			a1 = -1 * int(items[2])

		a2 = 0
		is_lt, is_gt = False, False
		if 'if' in items:
			is_lt = items[-2] == '<'
			it_gt = items[-2] == '>'
			a2 = int(items[-1])

		print(command)
		print(f'a0: {a0}, a1:{a1}, is_lt:{is_lt}, is_gt:{is_gt}, a2:{a2}')

def test_day11_part1():
	test = """
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""\
	.strip() \
	.splitlines()

	print('test_day11_part1')
	solve_day11_part1(test)
	solve_day11_part1(input_day11())

def test_day11_part2():
	test = """
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""\
	.strip() \
	.splitlines()

	print('test_day11_part2')
	solve_day11_part2(test)
	# solve_day11_part1(input_day11())

if __name__ == '__main__':
	test_day11_part1()
	test_day11_part2()
