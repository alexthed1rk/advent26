import re
from itertools import permutations

def input_day04():
	with open('input04.txt') as file:
		return file \
			.read() \
			.replace('?', '.') \
			.rstrip() \
			.splitlines()

# Advent of Code 2026
# Day 4: Part 1
def ordered_set(string_: str) -> str:
	ordered_list = list()
	for item in string_:
		if item not in ordered_list and item != '.':
			ordered_list.append(item)
	return "".join(ordered_list)

def solve_day04_part1(barcodes):
	score = 0
	for barcode in barcodes:
		charset = ordered_set(barcode)
		if len(charset) <= 1:
			score += 1
		else:
			print(f'{barcode:<10}', charset)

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
	# solve_day04_part1(input_day04())

if __name__ == '__main__':
	test_day04_part1()
