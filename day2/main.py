# red (r), orange (o), yellow (y), green (g), blue (b), and violet (v)
# vobbovyoybbvvryoyovbbrrb...
# r -> v = 5 step = (step[r] - step[v]) % 6
# v -> o = 2 step

import math


def read_file_char(file_name: str) -> str:
    with open(file_name) as f:
        data: str = f.read()
    return data

color_idx: dict[str, int] = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5,
    }

def solve():
    data: str = read_file_char("input.txt").strip()
    

    freq: dict[str, int] = {}
    for color in data:
        if color not in freq:
            freq[color] = 0
        freq[color] += 1

    total_distance: int = 0
    current_color: str = 'r'

    for char in data:
        diff: int = (color_idx[char] - color_idx[current_color]) % 6

        # if the difference is 0, means the next color is same as current
        # means the robot jump whole circle to reach the same color == 6 steps
        if diff == 0:
            total_distance += 6
        else:
            total_distance += diff

        current_color = char

    return total_distance

def solve2():
    data: str = read_file_char("input.txt").strip()

    # freq arr: index 0 -> 'r', 1 -> 'o', 2 -> 'y', 3 -> 'g', 4 -> 'b', 5 -> 'v'
    freq: list[int] = [0] * 6
    for ch in data:
        if ch in color_idx:
            freq[color_idx[ch]] += 1

    total_distance: int = 0
    curr_pos: int = 0  # xuất phát tại 'r' (index 0)
    remaining: int = sum(freq) # total number of colors remaining

    while remaining > 0:
        # find the next color that requires the maximum steps to reach
        # example: if you at 'r' you want to jump to another 'r' cause it takes 6 steps
        # if no 'r' left you will choose the next color is 'v' as it takes 5 steps from 'r'
        # and we will try to pop all 'v' out
        # but from 'v' you want to jump to 'b' as it takes (4-5) % 6 = 5 steps
        best_step: int = -1 # distance between curr_pos and the furthest color
        best_color: int = -1 # index of the furthest color from curr_pos

        # find furthest compare to current position
        for target in range(6):
            if freq[target] == 0:
                continue

            diff: int = (target - curr_pos) % 6
            step: int = 6 if diff == 0 else diff
            if step > best_step:
                best_step = step
                best_color = target

        total_distance += best_step
        freq[best_color] -= 1
        curr_pos = best_color
        remaining -= 1

    return total_distance

print(solve2())