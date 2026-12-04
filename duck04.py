import re
from itertools import permutations

def input_day04():
	with open('input04.txt') as file:
		return file \
			.read() \
			.replace('?', '.') \
			.rstrip() \
			.splitlines()

def rotate(string_):
	return [string_[i:] + string_[:i] for i in range(len(string_))]

def int_ceil(a, b):
	return (a + b - 1) // b

def minimal_rep(pattern, barcode, charset):
	for item in permutations(charset, len(charset)):
		rep_mult = int_ceil(len(barcode), len(item)) * len(item)
		rep = ''.join(item) * rep_mult

		for candidate in rotate(rep):
			candidate = candidate[:len(barcode)]
			if match := re.search(pattern, candidate):
				print(f'{barcode:<10}', ''.join(item), len(item), candidate)
				return len(item), True
	return 0, False

# def minimal_rep_p1(pattern, barcode, charset):
# 	box = list()
# 	for item in charset:
# 		cat = charset + item
# 		for toy in rotate(cat):
# 			box.append(toy)

# def minimal_rep_p1(pattern, barcode, charset):
# 	box = list()
# 	for item in charset[:-1]:
# 		cat = charset + item
# 		for toy in rotate(cat):
# 			box.append(toy)

# 	for i in range(len(charset)):
# 		for j in range(i + 2, len(charset)):
# 			cat = charset[:i] + charset[j] + charset[i:]
# 			box.append(cat)

# 	for item in box:
# 		rep_mult = int_ceil(len(barcode), len(item)) * len(item)
# 		rep = item * rep_mult

# 		for candidate in rotate(rep):
# 			candidate = candidate[:len(barcode)]
# 			if match := re.search(pattern, candidate):
# 				# print(f'{barcode:<10}', item, charset)
# 				return len(item), True
	# return 0, False

# Advent of Code 2026
# Day 4: Part 1
def ordered_set(string_: str) -> str:
	ordered_list = list()
	for item in string_:
		if item not in ordered_list and item != '.':
			ordered_list.append(item)
	return "".join(ordered_list)

def solve_day04_part1(barcodes):
	score, left = 0, 0
	for barcode in barcodes:
		barcode = barcode.rstrip('.')
		if len(barcode) == 0:
			score += 1
			continue

		charset = ordered_set(barcode)
		if len(charset) == 1:
			score += 1
		else:
			pattern = re.compile(barcode)

			score_, done = minimal_rep(pattern, barcode, charset)
			score += score_
			left += 1
			if done: continue

			# score_, done = minimal_rep_p1(pattern, barcode, charset)
			# score += score_
			# if done: continue

			# print(f'{barcode:<10}', charset)
			# left += 1

	print('Total Score:', score, 'Left:', left)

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

	# solve_day04_part1(test1)
	solve_day04_part1(input_day04())

if __name__ == '__main__':
	test_day04_part1()
