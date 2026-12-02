from itertools import pairwise

def read_lines(filename: str = 'input.txt') -> list[str]:
    return [line.rstrip('\n') for line in open(filename, 'r', encoding='utf-8')]

def dist(start: str, end: str) -> int:
    order = 'roygbv'
    diff = order.index(end) - order.index(start)
    return diff if diff > 0 else diff + 6

def run() -> None:
    result = sum(dist(start, end) for start, end in pairwise('r' + read_lines()[0]))
    print(result)

run()
