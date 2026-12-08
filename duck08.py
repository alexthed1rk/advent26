import typing

type Input = list[str] | list[typing.LiteralString]

def input_day08() -> list[str]:
	with open('input08.txt') as file:
		return file.read().strip().splitlines()

def solve_day08_part1(input: Input):
	for line in input:
		print(line)

def test_day08_part1():
	test = """
Seed: abcde
Password start: 60
Password length: 8
"""\
	.strip() \
	.splitlines()

	print('test_day08')
	solve_day08_part1(test)
	solve_day08_part1(input_day08())

if __name__ == '__main__':
	test_day08_part1()
