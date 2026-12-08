import typing
import math

type Input = list[str] | list[typing.LiteralString]

def input_day08() -> list[str]:
	with open('input08.txt') as file:
		return file.read().strip().splitlines()

def unwind_index(index, seed_length):
	step = (math.isqrt(8 * index + 1) - 1) // 2
	step_min_index = (step + 1) * step // 2 - step
	step_max_index = (step + 1) * step // 2 - 1

	if not step_min_index <= index <= step_max_index:
		step = step + 1
		step_min_index = (step + 1) * step // 2 - step

	index = 2 * step - 2 - index + step_min_index - seed_length
	return index

def solve_day08_part1(input: Input):
	seed   = input[0].split(' ')[-1]
	seed_length = len(seed)

	start  = int(input[1].split(' ')[-1])
	length = int(input[2].split(' ')[-1])

	indices = list()
	for round in range(start-1, start-1+length):
		index = round - seed_length
		index = unwind_index(index, seed_length)

		while index >= 0:
			index = unwind_index(index, seed_length)
		indices.append(index + seed_length)

	password = ''.join(seed[i] for i in indices)
	print(password)

def solve_day08_part2(input: Input):
	seed   = input[0].split(' ')[-1]
	seed_length = len(seed)

	start  = int(input[1].split(' ')[-1])
	length = int(input[2].split(' ')[-1])
	start += 100000000000000

	indices = list()
	for round in range(start-1, start-1+length):
		index = round - seed_length
		index = unwind_index(index, seed_length)

		while index >= 0:
			index = unwind_index(index, seed_length)
		indices.append(index + seed_length)

	password = ''.join(seed[i] for i in indices)
	print(password)

def test_day08_part1():
	test = """
Seed: abcde
Password start: 60
Password length: 8
"""\
	.strip() \
	.splitlines()

	print('test_day08_part1')
	solve_day08_part1(test)
	solve_day08_part1(input_day08())
	print()

def test_day08_part2():
	test = """
Seed: abcde
Password start: 60
Password length: 8
"""\
	.strip() \
	.splitlines()

	print('test_day08_part2')
	solve_day08_part2(test)
	solve_day08_part2(input_day08())

if __name__ == '__main__':
	test_day08_part1()
	test_day08_part2()
