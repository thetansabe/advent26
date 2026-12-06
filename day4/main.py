
def read_lines(file_name: str) -> list[str]:
    with open(file_name) as f:
        lines: list[str] = [line.strip() for line in f.readlines()]
    return lines

data: list[str] = read_lines("input.txt")

# e.g: ??bg?v?? (len = 8)
# if L = 4, split into chunks of size 4: ['??bg', '?v??']
# col:  0 1 2 3
# ch1:  ? ? b g
# ch2:  ? v ? ?
# -> valid because no column has two conflicting non-'?' characters (min L = 4)
def is_valid_length(line: str, length: int) -> bool:
    chunks: list[str] = [line[i:i + length] for i in range(0, len(line), length)]
    seen: list[str] = ['?'] * length

    for i in range(length):
        for chunk in chunks:
            if i >= len(chunk):
                continue

            ch: str = chunk[i]
            if ch == '?': #ignore
                continue

            if seen[i] != '?' and seen[i] != ch: # conflict found, this len cannot creates repeating chunks
                return False
            seen[i] = ch

    return True


def solve(line: str) -> int:
    # we don't know len of 1 chunk, so we will start from 1 to len(line)
    # remember we don't need len % L == 0 because an example: L of rgbrgbrgbr is 3 
    # means chunks of size 3: ['rgb', 'rgb', 'rgb', 'r']
    # last 'r' can be cut off as it doesn't conflict with any previous chunks
    # its like the bar code can go on so if the leftover don't conflict then fine

    for length in range(1, len(line) + 1):
        if is_valid_length(line, length):
            return length
    return len(line)

# print(sum(solve(line) for line in data))

# part 2 is we only have 1 line, the req is to find min L
def solve2() -> int:
    data_line: str = ""
    for line in data:
        data_line += line.strip()

    return solve(data_line)

print(solve2())