
def is_out_of_bounds(mainboard, i, j):
	n = len(mainboard)
	return not (0 <= i < n and 0 <= j < n)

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

def fix_mainboard(mainboard, i, j):
	if is_damaged_trace(mainboard, i, j):
		if is_F_trace(mainboard, i, j):
			return 'F', True
		if is_7_trace(mainboard, i, j):
			return '7', True
		if is_L_trace(mainboard, i, j):
			return 'L', True
		if is_J_trace(mainboard, i, j):
			return 'J', True
		if is_V_trace(mainboard, i, j):
			return '|', True
		if is_H_trace(mainboard, i, j):
			return '|', True
	return mainboard[i][j], False

def find_mainboard_cost(mainboard):
	trace_cost = {
		'|': 2,
		'-': 3,
		'F': 5,
		'7': 7,
		'L': 11,
		'J': 13,
	}

	mainboard_cost = 0
	for row_index, row in enumerate(mainboard):
		for col_index, item in enumerate(row):
			if item not in '.#':
				mainboard_cost += trace_cost[item] * (1 + row_index + 1000 * col_index)
	return mainboard_cost

def test_find_mainboard_cost():
	test1 = """
F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ
"""\
	.strip() \
	.splitlines()

	test2 = """
F-7
|#|
L-J
"""\
	.strip() \
	.splitlines()

	test3 = """
F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J
"""\
	.strip() \
	.splitlines()

	mainboard_cost1 = find_mainboard_cost(test1)
	assert mainboard_cost1 == 290521, 'Mainboard Cost1 mismatch'

	mainboard_cost2 = find_mainboard_cost(test2)
	assert mainboard_cost2 == 50104, 'Mainboard Cost2 mismatch'

	mainboard_cost3 = find_mainboard_cost(test3)
	assert mainboard_cost3 == 1853455, 'Mainboard Cost3 mismatch'

	print('Test Find Mainboard Cost:')
	print('Mainboard Cost1:', mainboard_cost1)
	print('Mainboard Cost2:', mainboard_cost2)
	print('Mainboard Cost3:', mainboard_cost3)

if __name__ == '__main__':
	test_find_mainboard_cost()
