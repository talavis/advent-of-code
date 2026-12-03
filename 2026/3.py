import time

import requests

day = 3
part1 = True
part2 = True
testing = True
active = True
timings = False

test_data = """
.##..
.##.#
.....
#.##.
..##.
"""

# test_data2 = """
# #.###
# .##.#
# ##.##
# .#.#.
# .##.#
# """

test_data2 = """
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""

test_ans1 = 2
test_ans2 = 6


def parse(indata):
    data_rows = indata.split("\n")
    data = [row for row in data_rows if row]
    return data


def calc(data):
    ans = 0
    for y in range(len(data)):
        for x in range(len(data[0])):
            if data[y][x] == "#":
                for i in range(x+1, len(data[0])):
                    if data[y][i] == "#":
                        diff = i-x
                        if y+diff < len(data):
                            if data[y+diff][x] == "#" and data[y+diff][x+diff] == "#":
                                ans += 1
    return ans


def calc2(data):
    end_x = len(data)
    end_y = len(data[0])
    trees = set()
    for i in range(len(data)):
        for j in range(len(data)):
            if data[i][j] == "#":
                trees.add((i, j))
    ordered_trees = sorted(trees)

    def test_squares(length, base, trees):
        squares = 0
        da = length
        db = 0
        while db < length:
            candidates = ((base[0]+da, base[1]+db), (base[0]+db, base[1]-da), (base[0]+da+db, base[1]+db-da))
            good = True
            for cand in candidates:
                if cand not in trees:
                    good = False
                    break
            if good:
                squares += 1

            da -= 1
            db += 1
        return squares

    squares = 0
    for tree in ordered_trees:
        for l in range(1, end_x - tree[0]):
            squares += test_squares(l, tree, trees)
    return squares


start_total = time.perf_counter()
if testing:
    if part1:
        start_test_part1 = time.perf_counter()
        test_data_p = parse(test_data)
        res1 = calc(test_data_p)
        end_test_part1 = time.perf_counter()
        print(
            f"Test part 1: {res1} ({test_ans1}){'   !!!' if res1 != test_ans1 else ''}"
        )

    if part2:
        start_test_part2 = time.perf_counter()
        test_data_p2 = parse(test_data2)
        res2 = calc2(test_data_p2)
        end_test_part2 = time.perf_counter()
        print(
            f"Test part 2: {res2} ({test_ans2}){'   !!!' if res2 != test_ans2 else ''}"
        )

if active:
    with open("cookie.dat") as f:
        cookies = {"session": f.read()}
    try:
        with open(f"{day}.txt") as f:
            raw = f.read()
    except FileNotFoundError:
        raw = requests.get(
            f"https://adventofcode.com/2026/day/{day}/input", cookies=cookies
        ).text
        with open(f"{day}.txt", "w") as outfile:
            outfile.write(raw)
    if part1:
        start_part1 = time.perf_counter()
        data = parse(raw)
        ans = calc(data)
        end_part1 = time.perf_counter()
        print(f"Part 1: {ans}")

    if part2:
        start_part2 = time.perf_counter()
        data = parse(raw)
        ans = calc2(data)
        end_part2 = time.perf_counter()
        print(f"Part 2: {ans}")

end_total = time.perf_counter()

if timings:
    print("Runtime:")
    if part1:
        if testing:
            print(f"Test 1: {end_test_part1 - start_test_part1} seconds")
        if active:
            print(f"Part 1: {end_part1 - start_part1} seconds")
    if part2:
        if testing:
            print(f"Test 2: {end_test_part2 - start_test_part2} seconds")
        if active:
            print(f"Part 2: {end_part2 - start_part2} seconds")
    print(f"Total: {end_total - start_total} seconds")
