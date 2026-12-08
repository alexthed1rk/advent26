import typing
import math

type Input = list[str] | list[typing.LiteralString]

def input_day08() -> list[str]:
	with open('input08.txt') as file:
		return file.read().strip().splitlines()

def solve_day08_part1(input: Input):
	seed   = input[0].split(' ')[-1]
	start  = int(input[1].split(' ')[-1])
	length = int(input[2].split(' ')[-1])

	buff = seed
	for index in range(5):
		buff = buff + buff[index:2*index+1][::-1]

	for i in range(start-1, start-1+length):
		D = i - len(seed)
		N = math.ceil((math.sqrt(8 * D + 1) - 1.0) / 2)
		N_min = (N + 1) * N // 2 - N
		N_max = (N + 1) * N // 2 - 1

		if D > N_max:
			N += 1
			N_min = (N + 1) * N // 2 - N
			N_max = (N + 1) * N // 2 - 1

		while D > len(seed):
			D = 2 * N - 2 - D + N_min - len(seed)
			if D < 0:
				break
			N = math.ceil((math.sqrt(8 * D + 1) - 1.0) / 2)
			N_min = (N + 1) * N // 2 - N
			N_max = (N + 1) * N // 2 - 1
			if D > N_max:
				N += 1
				N_min = (N + 1) * N // 2 - N
				N_max = (N + 1) * N // 2 - 1

		print(buff[len(seed) + D], end='')
	print()

def solve_day08_part2(input: Input):
	seed   = input[0].split(' ')[-1]
	start  = int(input[1].split(' ')[-1])
	length = int(input[2].split(' ')[-1])

	start += 100000000000000

	buff = seed
	for index in range(5):
		buff = buff + buff[index:2*index+1][::-1]

	for i in range(start-1, start-1+length):
		D = i - len(seed)
		N = math.ceil((math.sqrt(8 * D + 1) - 1.0) / 2)
		N_min = (N + 1) * N // 2 - N
		N_max = (N + 1) * N // 2 - 1

		if D > N_max:
			N += 1
			N_min = (N + 1) * N // 2 - N
			N_max = (N + 1) * N // 2 - 1

		while D > len(seed):
			D = 2 * N - 2 - D + N_min - len(seed)
			if D < 0:
				break
			N = math.ceil((math.sqrt(8 * D + 1) - 1.0) / 2)
			N_min = (N + 1) * N // 2 - N
			N_max = (N + 1) * N // 2 - 1
			if D > N_max:
				N += 1
				N_min = (N + 1) * N // 2 - N
				N_max = (N + 1) * N // 2 - 1

		print(buff[len(seed) + D], end='')
	print()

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

def test_day08_part2():
	test = """
Seed: abcde
Password start: 60
Password length: 8
"""\
	.strip() \
	.splitlines()

	print('test_day08')
	solve_day08_part2(test)
	solve_day08_part2(input_day08())

if __name__ == '__main__':
	test_day08_part1()
	test_day08_part2()
