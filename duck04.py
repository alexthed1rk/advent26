import re
from itertools import permutations

def input_day04():
	with open('input04.txt') as file:
		return file.read().replace('?', '.').rstrip().splitlines()

# Advent of Code 2026
# Day 4: Part 1
def ordered_set(list_) -> str:
	ordered_list = list()
	for item in list_:
		if item not in ordered_list and item != '.':
			ordered_list.append(item)
	return "".join(ordered_list)

def solve_day04_part1(barcodes):
	score = 0
	for barcode in barcodes:
		data = ordered_set(barcode)
		if len(data) <= 1:
			score += 1
		else:
			found = False
			pattern = re.compile(barcode)
			for attempt in range(len(data)):
				if found:
					break
				candidate = data + data[:attempt]
				tests = permutations(candidate, len(candidate))
				for test in tests:
					test_string = ''.join(test)*(len(barcode) // len(data) + 1)
					if match := re.search(pattern, test_string):
						print('Score:', len(candidate), barcode, ''.join(test), test_string)
						score += len(candidate)
						found = True
						break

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
