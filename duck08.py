import typing

type Input = list[str] | list[typing.LiteralString]

def input_day08() -> list[str]:
	with open('input08.txt') as file:
		return file.read().strip().splitlines()

def solve_day08_part1(input: Input):
	seed   = input[0].split(' ')[-1]
	start  = int(input[1].split(' ')[-1])
	length = int(input[2].split(' ')[-1])

	index = 0
	while True:
		if len(seed) > start + length - index:
			break

		seed = seed + seed[:index+1][::-1]
		seed = seed[1:]
		index += 1

	print("Seed:", seed[start-index-1:start+length-index-1])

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
