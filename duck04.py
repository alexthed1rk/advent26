
def input_day04():
	with open('input04.txt') as file:
		return file \
			.read() \
			.replace('?', '.') \
			.rstrip() \
			.splitlines()

def split_n(s, n):
	return [s[i: i + n] for i in range(0, len(s), n)]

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

		print(f'{barcode:<10}', charset)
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
