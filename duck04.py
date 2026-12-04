import re
from itertools import permutations

def input_day04():
	with open('input04.txt') as file:
		return file.read().replace('?', '.').rstrip().splitlines()

# Advent of Code 2026
# Day 4: Part 1
def ordered_set(string_: str) -> str:
	ordered_list = list()
	for item in string_:
		if item not in ordered_list and item != '.':
			ordered_list.append(item)
	return "".join(ordered_list)

def rotate(string_):
	return (string_[i:] + string_[:i] for i in range(len(string_)))

def no_adjacent_repeats(s: str) -> bool:
    return all(a != b for a, b in zip(s, s[1:]))

def test_data(pattern, data, barcode):
	if not no_adjacent_repeats(data):
		return 0, False

	for candidate in rotate(data):
		candidate = ''.join(candidate)
		if no_adjacent_repeats(candidate):
			test_string = candidate*(len(barcode) // len(data) + 1)
			if match := re.search(pattern, test_string):
				print('Score:', len(candidate), barcode, candidate, test_string)
				return len(candidate), True
	return 0, False

def solve_day04_part1(barcodes):
	score = 0
	for barcode in barcodes:
		data = ordered_set(barcode)
		if len(data) <= 1:
			print("Score: 1:", barcode)
			score += 1
		else:		
			found = False
			score_ = 0

			pattern = re.compile(barcode)
			score_, found = test_data(pattern, data, barcode)

			box = [data]
			while not found:
				new_box = list()
				for item in box:
					for char in data:
						if char != item[-1]:
							new_box.append(item + char)
				box = new_box

				for item in box:
					score_, found = test_data(pattern, item, barcode)
					if found:
						break

			score += score_

	print("Total Score:", score)

def test_day04_part1():
	test1 = """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""\
	.strip() \
	.replace('?', '.') \
	.splitlines()

	solve_day04_part1(test1)
	solve_day04_part1(input_day04())

if __name__ == '__main__':
	test_day04_part1()
