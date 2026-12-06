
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
# Day 4: Part 1, 2
def solve_day04_part1(barcodes):
	score = 0
	for barcode in barcodes:
		for i in range(1, len(barcode) + 1):
			masks = split_n(barcode, i)
			mask = masks[0]

			if len(masks) == 1:
				score += len(mask)
				break

			done = True
			for round in masks[1:]:
				match = match_code(mask, round)
				if not match:
					done = False
					break
				mask = fill_code(mask, round)

			if done:
				score += len(mask)
				break

	print('Score:', score)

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

	print('test_day04_part1')
	solve_day04_part1(test1)
	solve_day04_part1(input_day04())
	print()

def test_day04_part2():
	test0 = """
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""\
	.strip() \
	.replace('?', '.') \
	.splitlines()

	test1 = [''.join(test0)]
	test2 = [''.join(input_day04())]

	print('test_day04_part2')
	solve_day04_part1(test1)
	solve_day04_part1(test2)

if __name__ == '__main__':
	test_day04_part1()
	test_day04_part2()
