
def input_day04():
	with open('input04.txt') as file:
		return file.read().rstrip().splitlines()

# Advent of Code 2026
# Day 4: Part 1
def ordered_set(list_):
	ordered_list = list()
	for item in list_:
		if item not in ordered_list:
			ordered_list.append(item)
	return ordered_list

def solve_day04_part1(barcodes):
	for barcode in barcodes:
		# code = ordered_set(barcode)
		print(barcode)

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
	.splitlines()

	solve_day04_part1(test1)

if __name__ == '__main__':
	test_day04_part1()
