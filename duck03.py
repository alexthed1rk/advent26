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

def make_check_masks(n):
	cubes = list()
	for i in range(n - 1):
		p1x, p1y = i, 0
		p2x, p2y = n - 1, i
		p3x, p3y = n - i - 1, n - 1
		p4x, p4y = 0, n - 1 - i
		points = [
			{'x': p1x, 'y': p1y},
			{'x': p2x, 'y': p2y},
			{'x': p3x, 'y': p3y},
			{'x': p4x, 'y': p4y},
		]
		cubes.append(points)
	return cubes

def print_cube(cube, n):
	for i in range(n):
		for j in range(n):
			done = False
			for point in cube:
				if i == point['y'] and j == point['x']:
					print('#', end='')
					done = True
					break
			if not done:
				print('.', end='')
		print()
	print()

# Advent of Code 2026
# Day 3: Part 2
def solve_day03_part2(matrix):
	matrix = matrix.splitlines()
	n_rows = len(matrix)

	score = 0
	for window in range(2, n_rows + 1):
		masks = make_check_masks(window)
		for i in range(n_rows + 1 - window):
			for j in range(n_rows + 1 - window):
				for mask in masks:
					point0 = matrix[mask[0]['y'] + i][mask[0]['x'] + j]
					point1 = matrix[mask[1]['y'] + i][mask[1]['x'] + j]
					point2 = matrix[mask[2]['y'] + i][mask[2]['x'] + j]
					point3 = matrix[mask[3]['y'] + i][mask[3]['x'] + j]

					if (is_valid_point(point0) and
						is_valid_point(point1) and
						is_valid_point(point2) and
						is_valid_point(point3)):
						score += 1

	print("Score", score)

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

def test_day03_part2_square1():
	test1 = """
#...#
.....
.....
.....
#...#
""".strip()

	test2 = """
.#...
....#
.....
#....
...#.
""".strip()

	test3 = """
..#..
.....
#...#
.....
..#..
""".strip()

	test4 = """
....#..
.......
#......
.......
......#
.......
..#....
""".strip()

	solve_day03_part2(test1)
	solve_day03_part2(test2)
	solve_day03_part2(test3)
	solve_day03_part2(test4)

def test_day03_part2_square6():
	test1 = """
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
""".strip()

	test2 = """
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
""".strip()

	solve_day03_part2(test1)
	solve_day03_part2(test2)

def test_day03_part2_square5():
	test1 = """
#.###
.##.#
##.##
.#.#.
.##.#
""".strip()

	solve_day03_part2(test1)

def test_day03_part2_square196():
	test1 = """
#######
#######
#######
#######
#######
#######
#######
""".strip()

	solve_day03_part2(test1)

def test_day03_part1():
	print('test_day03_part1')
	test_day03_part1_square1()
	test_day03_part1_square2()
	test_day03_part1_square5()
	test_day03_part1_square30()
	solve_day03_part1(input_day03())
	print()

def test_day03_part2():
	print('test_day03_part2')
	test_day03_part2_square1()
	test_day03_part2_square6()
	test_day03_part2_square5()
	test_day03_part2_square196()
	solve_day03_part2(input_day03())
	print()

if __name__ == '__main__':
	test_day03_part1()
	test_day03_part2()
