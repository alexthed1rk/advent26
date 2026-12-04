from itertools import combinations

def input_day04():
	file = """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
""".strip().splitlines()
	return file

def input_day041():
	with open('input04.txt') as file:
		return file.read().rstrip().splitlines()

def ordered_set(list_):
	ordered_list = list()
	for item in list_:
		if item not in ordered_list:
			ordered_list.append(item)
	return ordered_list

def solve_day04_part1(barcodes):
	for barcode in barcodes:
		code = ordered_set(barcode)
		if len(code) <= 3 and '?' in code:
			continue
		if len(code) <= 2 and '?' not in code:
			continue

		if '?' not in code:
			print(barcode, ordered_set(barcode))

if __name__ == '__main__':
	solve_day04_part1(input_day041())
