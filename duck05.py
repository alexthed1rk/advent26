import itertools

def input_day05():
	with open('input05.txt') as file:
		return file.read().rstrip()

def run_command(score: int, command: str) -> int:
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

def solve_day05_part1(commands):
	command_list = commands.split()
	numbers_box = set()

	for i in range(1, 3 + 1):
		for item in itertools.product(command_list, repeat=i):
			score = 0
			for command in item:
				score = run_command(score, command)
			if score not in numbers_box:
				numbers_box.add(score)
				print(f'{score:<3}', item)

	print('Score:', sum(list(numbers_box)))

def test_day05_part1():
	test = '[9] [*9] [/2] [1->9] [oct] [bksp]'
	solve_day05_part1(test)
	solve_day05_part1(input_day05())

if __name__ == '__main__':
	test_day05_part1()
