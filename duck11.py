
def solve_day11_part1(commands):
	for command in commands:
		items = command.split(' ')
		print(items)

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

if __name__ == '__main__':
	test_day11_part1()
