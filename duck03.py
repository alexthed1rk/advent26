def input_day03():
	with open('input03.txt') as file:
		return file.read().rstrip()

# Advent of Code 2026
# Day 3: Part 1
def is_valid_point(point):
	return point == '#'

def solve_day03_part1(matrix):
	matrix = matrix.splitlines()
	n_rows = len(matrix)
	n_cols = n_rows

	score = 0
	for row in range(n_rows):
		for col in range(n_cols):
			point = matrix[row][col]
			if is_valid_point(point):
				for k in range(col + 1, n_cols):
					if is_valid_point(matrix[row][k]):
						m = row + k - col
						if (m < n_cols
							and is_valid_point(matrix[m][col])
							and is_valid_point(matrix[m][k])):
							score += 1
	print("Score:", score)

def test_day03_part1_square1():
	test1 = """
#...#
.....
.....
.....
#...#
""".strip()

	test2 = """
.#..#
.....
.....
.#..#
.....
""".strip()

	test3 = """
.....
.....
.##..
.##..
.....
""".strip()

	test4 = """
#.###
.##.#
##.##
.#.#.
.##.#
""".strip()

	solve_day03_part1(test1)
	solve_day03_part1(test2)
	solve_day03_part1(test3)
	solve_day03_part1(test4)

def test_day03_part1_square2():
	test1 = """
#..#
.##.
.##.
#..#
""".strip()
	test2 = """
#...#
.....
..#.#
.....
#.#.#
""".strip()
	test3 = """
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
""".strip()

	test4 = """
.##..
.##.#
.....
#.##.
..##.
""".strip()

	solve_day03_part1(test1)
	solve_day03_part1(test2)
	solve_day03_part1(test3)
	solve_day03_part1(test4)

def test_day03_part1_square5():
	test = """
#.#.#
.....
#.#.#
.....
#.#.#
""".strip()

	solve_day03_part1(test)

def test_day03_part1_square30():
	test = """
#####
#####
#####
#####
#####
""".strip()

	solve_day03_part1(test)


def test_day03_part1():
	print('test_day03_part1')
	test_day03_part1_square1()
	test_day03_part1_square2()
	test_day03_part1_square5()
	test_day03_part1_square30()
	solve_day03_part1(input_day03())

if __name__ == '__main__':
	test_day03_part1()
