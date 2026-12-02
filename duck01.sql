-- Advent of Code 2026
-- Day 1: Part 1
select
	product(input_t.column0)::int64 as column0
from (
	select
		input_t.column0
	from read_csv('input01.txt') input_t
	group by input_t.column0
	order by count(input_t.column0) desc
	limit 3
) input_t
;

-- Advent of Code 2026
-- Day 1: Part 2
select
	product(input_t.column0)::int64 as column0
from (
	select
		input_t.column0
	from read_csv('input01.txt') input_t
	group by input_t.column0
	order by count(input_t.column0) asc
	limit 3
) input_t
;
