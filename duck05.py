import gc
import itertools
import zlib

def input_day05():
	with open('input05.txt') as file:
		return file.read().rstrip()

def run_command_part1(score: int, command: str) -> int:
	if command == '[9]':
		score = score * 10 + 9
	elif command == '[3]':
		score = score * 10 + 3
	elif command == '[5]':
		score = score * 10 + 5
	elif command == '[*7]':
		score *= 7
	elif command == '[*9]':
		score *= 9
	elif command == '[/2]':
		score //= 2
	elif command == '[/3]':
		score //= 3
	elif command == '[0->9]':
		score_string = str(score)\
			.replace('0', '9')
		score = int(score_string)
	elif command == '[1->9]':
		score_string = str(score)\
			.replace('1', '9')
		score = int(score_string)
	elif command == '[oct]':
		score = int(oct(score)[2:])
	elif command == '[bksp]':
		score //= 10

	return score

def run_command_part2(score: int, command: str):
	guard = 10_000

	if command == '[9]':
		guard = score * 10 + 9
	elif command == '[3]':
		guard = score * 10 + 3
	elif command == '[5]':
		guard = score * 10 + 5
	elif command == '[*7]':
		guard = score * 7
	elif command == '[*9]':
		guard = score * 9
	elif command == '[/2]':
		guard = score // 2
	elif command == '[/3]':
		guard = score // 3
	elif command == '[0->9]':
		score_string = str(score)\
			.replace('0', '9')
		guard = int(score_string)
	elif command == '[1->9]':
		score_string = str(score)\
			.replace('1', '9')
		guard = int(score_string)
	elif command == '[oct]':
		guard = int(oct(score)[2:])
	elif command == '[bksp]':
		guard = score // 10

	if guard < 10_000:
		return guard, True
	else:
		return score, False

def solve_day05_part1(commands):
	command_list = commands.split()
	numbers_box = set()

	for i in range(1, 3 + 1):
		for item in itertools.product(command_list, repeat=i):
			score = 0
			for command in item:
				score = run_command_part1(score, command)
			if score not in numbers_box:
				numbers_box.add(score)

	print('Score:', sum(list(numbers_box)))

def solve_day05_part2(commands):
	command_list = commands.split()
	numbers_box = set()

	for i in range(1, 3 + 1):
		for item in itertools.product(command_list, repeat=i):
			score = 0
			for command in item:
				score = run_command_part1(score, command)
			if score not in numbers_box:
				numbers_box.add(score)

	current_numbers_count = len(numbers_box)
	current_box = numbers_box.copy()

	while True:
		search_box = set()
		for item in current_box:
			for command in command_list:
				score, score_ok = run_command_part2(item, command)
				if score_ok:
					search_box.add(score)

		if not search_box:
			break

		numbers_box.update(search_box)
		numbers_count = len(numbers_box)

		if current_numbers_count == numbers_count:
			break

		del current_box
		current_box = search_box
		current_numbers_count = numbers_count

	print('Score:', sum(numbers_box))

def test_day05_part1():
	test = '[9] [*9] [/2] [1->9] [oct] [bksp]'
	print('test_day05_part1')
	solve_day05_part1(test)
	solve_day05_part1(input_day05())
	print()

def test_day05_part2():
	test = '[9] [*9] [/2] [1->9] [oct] [bksp]'
	print('test_day05_part2')
	solve_day05_part2(test)
	solve_day05_part2(input_day05())
	print()

if __name__ == '__main__':
	test_day05_part1()
	test_day05_part2()
