
def is_out_of_bounds(mainboard, i, j):
	length = len(mainboard)
	return not (0 <= i < length and 0 <= j < length)

def is_t_bound(mainboard, i, j):
	if not is_out_of_bounds(mainboard, i-1, j):
		return mainboard[i-1][j] in '#-LJ'
	return True

def is_b_bound(mainboard, i, j):
	if not is_out_of_bounds(mainboard, i+1, j):
		return mainboard[i+1][j] in '#-F7'
	return True

def is_l_bound(mainboard, i, j):
	if not is_out_of_bounds(mainboard, i, j-1):
		return mainboard[i][j-1] in '#|7J'
	return True

def is_r_bound(mainboard, i, j):
	if not is_out_of_bounds(mainboard, i, j+1):
		return mainboard[i][j+1] in '#|FL'
	return True

def is_damaged_trace(mainboard, i, j):
	return (
		not is_out_of_bounds(mainboard, i, j)
		and mainboard[i][j] == '.'
	)

def is_F_trace(mainboard, i, j):
	return (
		is_t_bound(mainboard, i, j)
		and is_l_bound(mainboard, i, j)
		and not is_r_bound(mainboard, i, j)
		and not is_b_bound(mainboard, i, j)
	)

def is_7_trace(mainboard, i, j):
	return (
		is_t_bound(mainboard, i, j)
		and is_r_bound(mainboard, i, j)
		and not is_l_bound(mainboard, i, j)
		and not is_b_bound(mainboard, i, j)
	)

def is_L_trace(mainboard, i, j):
	return (
		is_l_bound(mainboard, i, j)
		and is_b_bound(mainboard, i, j)
		and not is_t_bound(mainboard, i, j)
		and not is_r_bound(mainboard, i, j)
	)

def is_J_trace(mainboard, i, j):
	return (
		is_r_bound(mainboard, i, j)
		and is_b_bound(mainboard, i, j)
		and not is_t_bound(mainboard, i, j)
		and not is_l_bound(mainboard, i, j)
	)

def is_V_trace(mainboard, i, j):
	return (
		not is_t_bound(mainboard, i, j)
		and not is_b_bound(mainboard, i, j)
		and not is_damaged_trace(mainboard, i-1, j)
		and not is_damaged_trace(mainboard, i+1, j)
	)

def is_H_trace(mainboard, i, j):
	return (
		not is_l_bound(mainboard, i, j)
		and not is_r_bound(mainboard, i, j)
		and not is_damaged_trace(mainboard, i, j-1)
		and not is_damaged_trace(mainboard, i, j+1)
	)

def is_F_trace_relax(mainboard, i, j):
	return (
		not is_r_bound(mainboard, i, j)
		and not is_b_bound(mainboard, i, j)
		and not is_damaged_trace(mainboard, i, j+1)
		and not is_damaged_trace(mainboard, i+1, j)
	)

def is_7_trace_relax(mainboard, i, j):
	return (
		not is_l_bound(mainboard, i, j)
		and not is_b_bound(mainboard, i, j)
		and not is_damaged_trace(mainboard, i, j-1)
		and not is_damaged_trace(mainboard, i+1, j)
	)

def is_L_trace_relax(mainboard, i, j):
	return (
		not is_t_bound(mainboard, i, j)
		and not is_r_bound(mainboard, i, j)
		and not is_damaged_trace(mainboard, i-1, j)
		and not is_damaged_trace(mainboard, i, j+1)
	)

def is_J_trace_relax(mainboard, i, j):
	return (
		not is_t_bound(mainboard, i, j)
		and not is_l_bound(mainboard, i, j)
		and not is_damaged_trace(mainboard, i-1, j)
		and not is_damaged_trace(mainboard, i, j-1)
	)

def is_V_trace_relax(mainboard, i, j):
	return (
		is_l_bound(mainboard, i, j)
		and is_r_bound(mainboard, i, j)
		and (
			(
				not is_t_bound(mainboard, i, j)
				and not is_damaged_trace(mainboard, i-1, j))
			or (
				not is_b_bound(mainboard, i, j)
				and not is_damaged_trace(mainboard, i+1, j)
			)
		)
	)

def is_H_trace_relax(mainboard, i, j):
	return (
		is_t_bound(mainboard, i, j)
		and is_b_bound(mainboard, i, j)
		and (
			(
				not is_l_bound(mainboard, i, j)
				and not is_damaged_trace(mainboard, i, j-1))
			or (
				not is_r_bound(mainboard, i, j)
				and not is_damaged_trace(mainboard, i, j+1)
			)
		)
	)

def is_F_trace_cost(mainboard, i, j):
	return (
		is_l_bound(mainboard, i, j)
		and not is_r_bound(mainboard, i, j)
		and not is_damaged_trace(mainboard, i, j+1)
	) or (
		is_t_bound(mainboard, i, j)
		and not is_b_bound(mainboard, i, j)
		and not is_damaged_trace(mainboard, i+1, j)
	)

def is_7_trace_cost(mainboard, i, j):
	return (
		is_r_bound(mainboard, i, j)
		and not is_l_bound(mainboard, i, j)
		and not is_damaged_trace(mainboard, i, j-1)
	) or (
		is_t_bound(mainboard, i, j)
		and not is_b_bound(mainboard, i, j)
		and not is_damaged_trace(mainboard, i+1, j)
	)

def is_L_trace_cost(mainboard, i, j):
	return (
		is_l_bound(mainboard, i, j)
		and not is_r_bound(mainboard, i, j)
		and not is_damaged_trace(mainboard, i, j+1)
	) or (
		is_b_bound(mainboard, i, j)
		and not is_t_bound(mainboard, i, j)
		and not is_damaged_trace(mainboard, i-1, j)
	)

def is_J_trace_cost(mainboard, i, j):
	return (
		is_r_bound(mainboard, i, j)
		and not is_l_bound(mainboard, i, j)
		and not is_damaged_trace(mainboard, i, j-1)
	) or (
		is_b_bound(mainboard, i, j)
		and not is_t_bound(mainboard, i, j)
		and not is_damaged_trace(mainboard, i-1, j)
	)

def fix_trace(mainboard, i, j):
	if is_damaged_trace(mainboard, i, j):
		# exact rules set
		if is_V_trace(mainboard, i, j):
			return '|', False
		if is_H_trace(mainboard, i, j):
			return '-', False
		if is_F_trace(mainboard, i, j):
			return 'F', False
		if is_7_trace(mainboard, i, j):
			return '7', False
		if is_L_trace(mainboard, i, j):
			return 'L', False
		if is_J_trace(mainboard, i, j):
			return 'J', False

		# relaxed rules set
		if is_V_trace_relax(mainboard, i, j):
			return '|', False
		if is_H_trace_relax(mainboard, i, j):
			return '-', False
		if is_F_trace_relax(mainboard, i, j):
			return 'F', False
		if is_7_trace_relax(mainboard, i, j):
			return '7', False
		if is_L_trace_relax(mainboard, i, j):
			return 'L', False
		if is_J_trace_relax(mainboard, i, j):
			return 'J', False

		# cost based rules set
		if is_F_trace_cost(mainboard, i, j):
			return 'F', False
		if is_7_trace_cost(mainboard, i, j):
			return '7', False
		if is_L_trace_cost(mainboard, i, j):
			return 'L', False
		if is_J_trace_cost(mainboard, i, j):
			return 'J', False
	return mainboard[i][j], True

def print_mainboard(mainboard):
	for item in mainboard:
		print(item)

def string_replace(a, i, item):
	return a[:i] + item + a[i+1:]

def fix_mainboard(mainboard):
	while True:
		not_done = False
		length = len(mainboard)
		for row_index in range(length):
			for col_index in range(length):
				trace, trace_ok = fix_trace(mainboard, row_index, col_index)
				if not trace_ok:
					mainboard[row_index] = string_replace(mainboard[row_index], col_index, trace)
				not_done = not_done or not trace_ok
		if not not_done:
			break
	return mainboard

def find_mainboard_cost(mainboard):
	trace_cost = {
		'|': 2,
		'-': 3,
		'F': 5,
		'7': 7,
		'L': 11,
		'J': 13,
	}

	length = len(mainboard)
	mainboard_cost = 0
	for row_index in range(length):
		for col_index in range(length):
			trace = mainboard[row_index][col_index]
			if trace not in '.#':
				weigth = (1 + row_index + 1000 * col_index)
				mainboard_cost += weigth * trace_cost[trace]
	return mainboard_cost

def solve_day09_part1(mainboard):
	mainboard = fix_mainboard(mainboard)
	mainboard_cost = find_mainboard_cost(mainboard)
	return mainboard, mainboard_cost

def input_day09():
	with open('input09.txt') as file:
		return file.read().strip().splitlines()

def test_day09_part1():
	test1 = """
...#..
......
F...F.
L..7..
......
...#..
"""\
	.strip() \
	.splitlines()

	test2 = """
...
.#.
...
"""\
	.strip() \
	.splitlines()

	test3 = """
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""\
	.strip() \
	.splitlines()

	tests = [test1, test2, test3, input_day09()]
	for test_index, test in enumerate(tests):
		print(f'Fix Mainboard{test_index+1}')
		print_mainboard(test)
		print()
		test, test_cost = solve_day09_part1(test)
		print_mainboard(test)
		print(f'Mainboard Cost{test_index+1}:', test_cost)
		print()
	print()

if __name__ == '__main__':
	test_day09_part1()
