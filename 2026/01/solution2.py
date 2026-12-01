from collections import Counter

def read_lines(filename: str = 'input.txt') -> list[str]:
    return [line.rstrip('\n') for line in open(filename, 'r', encoding='utf-8')]

def run() -> None:
    ids = list(map(int, read_lines()))
    cnt = Counter(ids)
    a, b, c = sorted(cnt.items(), key=lambda x: x[1])[:3]
    print(a[0] * b[0] * c[0])

run()
