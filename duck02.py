from collections import Counter

def input_day02():
	with open('input02.txt') as file:
		return file.read().rstrip()

# Advent of Code 2026
# Day 2: Part 1
def access_program(program, program_index):
	return program[program_index]

def access_waypoints(waypoints, index):
	return waypoints[index % len(waypoints)]

def solve_day02_part1(waypoints, program):
	score = 0
	last_index = 0

	program_index = 0
	waypoints_index = 1

	while True:
		code = access_program(program, program_index)
		waypoint = access_waypoints(waypoints, waypoints_index)

		if waypoint == code:
			score += waypoints_index - last_index
			last_index = waypoints_index

			program_index += 1
			if program_index == len(program):
				break

		waypoints_index += 1

	print("Score:", score)

# Advent of Code 2026
# Day 2: Part 2
def access_codes(counter):
	codes = list()
	for code in counter.keys():
		if counter[code] != 0:
			codes.append(code)
	return codes

def travel(waypoints, code, index):
	while True:
		waypoint = access_waypoints(waypoints, index)
		if waypoint == code:
			break
		index += 1
	return index

def find_best_code(waypoints, codes, index):
	best_code = ''
	best_index = 0
	for code in codes:
		travel_index = travel(waypoints, code, index)
		if travel_index > best_index:
			best_index = travel_index
			best_code = code
	return best_code, best_index

def solve_day02_part2(waypoints, program):
	score = 0
	last_index = 0

	counter = Counter(program)

	while True:
		codes = access_codes(counter)
		best_code, best_index = find_best_code(waypoints, codes, last_index + 1)

		score += best_index - last_index
		last_index = best_index

		counter[best_code] -= 1
		if counter.total() == 0:
			break

	print("Score:", score)

def test_day02_part1():
	print('test_day02_part1')
	waypoints = 'roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv'
	solve_day02_part1(waypoints, 'obbvb')
	solve_day02_part1(waypoints, 'roygbv')
	solve_day02_part1(waypoints, 'vbgyor')
	solve_day02_part1(waypoints, 'vvvvvv')
	solve_day02_part1(waypoints, input_day02())
	print()

def test_day02_part2():
	print('test_day02_part2')
	waypoints = 'roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv'
	solve_day02_part2(waypoints, 'rybryb')
	solve_day02_part2(waypoints, 'vrvbvg')
	solve_day02_part2(waypoints, 'groovyyoyo')
	solve_day02_part2(waypoints, 'roygbvroygbvroygbv')
	solve_day02_part2(waypoints, input_day02())
	print()

if __name__ == '__main__':
	test_day02_part1()
	test_day02_part2()
