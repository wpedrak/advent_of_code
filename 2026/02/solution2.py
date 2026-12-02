def read_lines(filename: str = 'input.txt') -> list[str]:
    return [line.rstrip('\n') for line in open(filename, 'r', encoding='utf-8')]

def dist(start: str, end: str) -> int:
    order = 'roygbv'
    diff = order.index(end) - order.index(start)
    return diff if diff > 0 else diff + 6

def run() -> None:
    program = read_lines()[0]
    colors = set(program)

    result = 6 * (len(program) - len(colors))
    current_color = 'r'
    while colors:
        next_color = max(colors, key=lambda x: dist(current_color, x))
        result += dist(current_color, next_color)
        colors -= {next_color}
        current_color = next_color
    
    print(result)

run()
