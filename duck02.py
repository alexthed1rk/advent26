# from collections import Counter

def input_day02():
	with open('input02.txt') as file:
		return file.read().rstrip()

# Advent of Code 2026
# Day 1: Part 1
def solve_day02_par1(waypoints, program):
	score = 0
	last_index = 0

	program_index = 0
	waypoints_index = 1

	while True:
		code = program[program_index]
		waypoint = waypoints[waypoints_index % len(waypoints)]

		if waypoint == code:
			score += waypoints_index - last_index
			last_index = waypoints_index

			program_index += 1
			if program_index == len(program):
				break

		waypoints_index += 1

	print("Score:", score)

def test_day02_part1():
	waypoints = 'roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv'
	solve_day02_par1(waypoints, 'obbvb')
	solve_day02_par1(waypoints, 'roygbv')
	solve_day02_par1(waypoints, 'vbgyor')
	solve_day02_par1(waypoints, 'vvvvvv')
	solve_day02_par1(waypoints, input_day02())

if __name__ == '__main__':
	test_day02_part1()
