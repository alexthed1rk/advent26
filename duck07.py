import typing
import numpy as np
import numpy.typing as npt

type Matrix = npt.NDArray[np.float32]
type Input = list[str] | list[typing.LiteralString]

def input_day07() -> list[str]:
	with open('input07.txt') as file:
		return file.read().strip().splitlines()

def detect_symbols(commands: Input) -> dict[str, int]:
	index = 0
	symbols = dict()
	for command in commands:
		shards = command.split()

		item = shards[0]
		if item not in symbols:
			symbols[item] = index
			index += 1

		if 'from' in shards:
			item = shards[-1]
			if item not in symbols:
				symbols[item] = index
				index += 1
			continue

		if 'between' in shards:
			item = shards[-1]
			if item not in symbols:
				symbols[item] = index
				index += 1

			item = shards[3]
			if item not in symbols:
				symbols[item] = index
				index += 1
			continue

	return symbols

def define_system(commands: Input, symbols: dict[str, int]) -> tuple[Matrix, Matrix]:
	n_rows, n_cols = len(commands), len(symbols)

	A = np.zeros(shape=(n_rows, n_cols), dtype=np.float32)
	b = np.zeros(shape=(n_rows, 2), dtype=np.float32)

	for index, command in enumerate(commands):
		shards = command.split()

		itemA = shards[0]
		A[index, symbols[itemA]] = 1.0

		if 'at' in shards:
			itemB = shards[-1].split(',')
			b[index, 0] = int(itemB[0])
			b[index, 1] = int(itemB[1])
			continue

		if 'from' in shards:
			itemB = shards[-1]
			A[index, symbols[itemB]] = -1.0

			itemC = shards[2].split(',')
			b[index, 0] = int(itemC[0])
			b[index, 1] = int(itemC[1])
			continue

		if 'between' in shards:
			itemB = shards[3]
			A[index, symbols[itemB]] = -0.5

			itemC = shards[-1]
			A[index, symbols[itemC]] = -0.5
			continue

	return A, b

def find_position(coeffs: Matrix, index: int) -> Matrix:
	n_cols = len(coeffs)
	matrix = np.zeros(shape=(1, n_cols), dtype=np.float32)
	matrix[0, index] = 1.0
	return matrix @ coeffs

def solve_day07_part1(commands: Input):
	symbols = detect_symbols(commands)
	A, b = define_system(commands, symbols)
	coeffs = np.linalg.lstsq(A, b)[0]

	shovel = find_position(coeffs, symbols['SHOVEL'])
	print('Shovel:', shovel)

	if 'X' in symbols:
		x = find_position(coeffs, symbols['X'])
		print('X:', x)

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
	solve_day07_part1(input_day07())
	print()

if __name__ == '__main__':
	test_day07_part1()
