
# read to 2D array of characters
def read_file_2d(file_name: str) -> list[list[str]]:
    with open(file_name) as f:
        data: list[list[str]] = [list(line.strip()) for line in f.readlines()]
    return data


def solve() -> int:
    data: list[list[str]] = read_file_2d("input.txt")
    m: int = len(data)
    n: int = len(data[0]) if m > 0 else 0
    d: int = 1 # start to find square of size 2x2
    total_squares: int = 0

    # iter thru each char, check right, down, diag items is also '#' then its a square
    # increase delimiter for each square found to find another square
    while d < min(m, n):
        for row in range(m):
            for col in range(n):
                if row + d >= m or col + d >= n:
                    continue

                if data[row][col] != '#':
                    continue

                if data[row][col + d] == '#' and data[row + d][col] == '#' and data[row + d][col + d] == '#':
                    total_squares += 1

        d += 1

    return total_squares


print(solve())