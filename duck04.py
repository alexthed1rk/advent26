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

def minimal_rep_p1(pattern, barcode, charset):
	box = list()
	for item in charset:
		new_charset = charset + item
		for item in permutations(new_charset, len(new_charset)):
			box.append(''.join(item))

	for item in box:
		rep_mult = int_ceil(len(barcode), len(item)) * len(item)
		rep = item * rep_mult

		for candidate in rotate(rep):
			candidate = candidate[:len(barcode)]
			if match := re.search(pattern, candidate):
				print(f'{barcode:<10}', charset, item, len(item), candidate)
				return len(item), True
	return 0, False

	# for char in charset:
	# 	new_charset = charset + char
	# 	for item in permutations(new_charset, len(new_charset)):
	# 		rep_mult = int_ceil(len(barcode), len(item)) * len(item)
	# 		rep = ''.join(item) * rep_mult

	# 		for candidate in rotate(rep):
	# 			candidate = candidate[:len(barcode)]
	# 			if match := re.search(pattern, candidate):
	# 				# print(f'{barcode:<10}', ''.join(item), len(item), candidate)
	# 				return len(item), True
	# return 0, False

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
	disc, fill = 0, 0
	ordered_list = list()
	for item in string_:
		if item == '.':
			fill += 1
		elif item not in ordered_list:
			ordered_list.append(item)
		else:
			disc += 1
	return "".join(ordered_list), disc, fill

def solve_day04_part1(barcodes):
	score, left = 0, 0
	for barcode in barcodes:
		shrimp = barcode.strip('.')
		if not shrimp:
			# print(f'{barcode:<10}', 'empty!: 1')
			score += 1
			continue

		if len(shrimp) == 1:
			# print(f'{barcode:<10}', 'single!: 1')
			score += 1
			continue

		charset, disc, fill = ordered_set(shrimp)
		if fill == 0:
			# print(f'{barcode:<10}', 'shrimp:', len(charset))
			score += len(charset)
			continue

		if len(charset) == 1:
			# print(f'{barcode:<10}', 'single!: 1')
			score += 1
			continue

		if len(charset) + 1 == len(shrimp):
			# print(f'{shrimp:<10}', disc, fill)
			score += len(shrimp)
			continue

		if len(charset) == 2 and fill % 2 == 0 and disc == 0:
			# print(f'{shrimp:<10}', disc, fill)
			score += 2
			continue

		if len(charset) == 2 and fill % 2 == 1 and disc == 0:
			# print(f'{shrimp:<10}', disc, fill)
			score += 3
			continue

		# palindrome
		flag = True
		rshrimp = shrimp[::-1]
		for i in range(len(shrimp)):
			if shrimp[i] == '.' or rshrimp[i] == '.':
				continue
			if shrimp[i] != rshrimp[i]:
				flag = False
		if flag:
			print(f'{shrimp:<10}', disc, fill)
			score += len(shrimp)
			continue

		print(f'{shrimp:<10}', disc, fill)
		left += 1

		# if fill == 1:
		# print(f'{shrimp:<10}', disc, fill)
		# left += 1

		# print('Hello:', barcode, shrimp)
		# barcode = barcode.rstrip('.')
		# if len(barcode) == 0:
		# 	score += 1
		# 	print('done:1')
		# 	continue

		# charset = ordered_set(barcode)
		# if len(charset) == 1:
		# 	score += 1
		# else:
		# 	pattern = re.compile(barcode)

		# 	score_, done = minimal_rep(pattern, barcode, charset)
		# 	score += score_
		# 	# left += 1
		# 	if done: continue

		# 	# minimal_rep_p1(pattern, barcode, charset)
		# 	# break
		# 	score_, done = minimal_rep_p1(pattern, barcode, charset)
		# 	score += score_
		# 	left += 1
		# 	break
		# 	# if done: continue

		# 	# print(f'{barcode:<10}', charset)
		# 	# left += 1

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
