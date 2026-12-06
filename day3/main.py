from typing import Optional
# read to 2D array of characters
def read_file_2d(file_name: str) -> list[list[str]]:
    with open(file_name) as f:
        data: list[list[str]] = [list(line.strip()) for line in f.readlines()]
    return data

data: list[list[str]] = read_file_2d("input.txt")
m: int = len(data)
n: int = len(data[0]) if m > 0 else 0
d: int = 1 # start to find square of size 2x2

def solve() -> int:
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

def find_C_or_D(x: int, y:int, dX: int, dY: int) -> Optional[tuple[int, int]]:
    new_x: int = x - dY
    new_y: int = y + dX
    if 0 <= new_x < m and 0 <= new_y < n and data[new_x][new_y] == '#':
        return (new_x, new_y)
    return None

def solve2() -> int:
    total_squares: int = 0
    # idea is we will assume A, B is the top-left and top-right corners of a square
    # we cal vector AB = (B.x - A.x, B.y - A.y) = (dX, dY)
    # then we find C = (A.x - dY, A.y + dX) and D = (B.x - dY, B.y + dX)
    # if C and D are also '#' then we have found a square

    # iter thru each char, check right, down, diag items is also '#' then its a square
    # increase delimiter for each square found to find another square
    found_squares: set = set() #{((row, col), (b_row, b_col), (c_row, c_col), (d_row, d_col)), ...}
    for row in range(m):
        for col in range(n):            
            if data[row][col] != '#':
                continue

            # we will iter thru all possible B points to the right of A
            for b_row in range(m):
                for b_col in range(n):
                    if data[b_row][b_col] != '#':
                        continue

                    # if is '#' we need to differ it from A
                    if b_row == row and b_col == col:
                        continue
                    B: tuple[int, int] = (b_row, b_col)
                    dX: int = B[0] - row
                    dY: int = B[1] - col
                    C: Optional[tuple[int, int]] = find_C_or_D(row, col, dX, dY)
                    D: Optional[tuple[int, int]] = find_C_or_D(B[0], B[1], dX, dY)
                    if C is None or D is None:
                        continue

                    # sort list of tuples works by compare a1 with a2, ... if they equal compare next element
                    # e.g [(1, 2), (0, 0), (1, 0), (0, 2)] -> sorted -> [(0, 0), (0, 2), (1, 0), (1, 2)]
                    square: tuple = tuple(sorted([(row, col), B, C, D]))
                    if square not in found_squares:
                        found_squares.add(square)
                        total_squares += 1
    
    return total_squares

print(solve2())