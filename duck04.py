
def input_day04():
	with open('input04.txt') as file:
		return file \
			.read() \
			.replace('?', '.') \
			.rstrip() \
			.splitlines()

def split_n(s, n):
	box = [s[i: i + n] for i in range(0, len(s), n)]
	if len(box[-1]) != n:
		box[-1] += '.'*(n - len(box[-1]))
	return box

def match_code(a, b):
	match = list()
	for i in range(len(a)):
		if a[i] == '.' or b[i] == '.':
			match.append(True)
		else:
			match.append(a[i] == b[i])
	return all(match)

def fill_code(a, b):
	fill = a
	for i in range(len(a)):
		if fill[i] == '.' and b[i] != '.':
			fill = fill[:i] + b[i] + fill[i+1:]
	return fill

# Advent of Code 2026
# Day 4: Part 1
def solve_day04_part1(barcodes):
	score = 0
	left = 0
	for barcode in barcodes:
		charset = set(barcode)

		# case 1: '.' or a single char with '.'
		if '.' in charset and len(charset) <= 2:
			score += 1
			# print(f'{barcode:<10}', charset)
			continue

		# case 2: '.' isn't present and charset = barcode
		if '.' not in charset and len(charset) == len(barcode):
			score += len(charset)
			# print(f'{barcode:<10}', charset)
			continue

		# case 3: all left len 2 are 'ii' so don't worry
		if len(barcode) == 2 and len(charset) == 1:
			score += 1
			# print(f'{barcode:<10}', charset)
			continue

		# for i in range(2, len(barcode) + 1):
			# masks = split_n(barcode, i)

			# case 1: a single mask left:
			# add mask width as score
			# if len(masks) == 1:
			# 	score += len(masks[0])
			# 	print(f'{barcode:<10}', charset, masks)
			# 	break

			# break

		# if done:

		left += 1

	print('Score:', score, 'Left:', left)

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
