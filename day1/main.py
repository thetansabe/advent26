def read_input(file_name: str) -> list[str]:
    with open(file_name) as f:
        data: str = f.read()
        lines: list[str] = data.splitlines()
    return lines

# find 3 most frequent numbers
# multiply them

def solve():
    lines: list[str] = read_input("input.txt")
    # Add your solution logic here

    freq: dict[int, int] = {}

    for l in lines:
        num: int = int(l)
        if num in freq:
            freq[num] += 1
        else:
            freq[num] = 1

    # sort by value in descending order and take the top three
    top_three: list[int] = sorted(freq, key=freq.get, reverse=False)[:3]
    return top_three[0] * top_three[1] * top_three[2]
print(solve())