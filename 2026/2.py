import time
import requests

day = 2
part1 = True
part2 = True
testing = True
active = True
timings = True

test_data = """roygbv"""

test_data2 = "vrvbvg"

test_ans1 = 11
test_ans2 = 33


def parse(indata):
    return indata.strip()


def calc(data):
    pattern = "roygbv"
    pos = 0
    for c in data:
        curr = pos % len(pattern)
        move = pattern.index(c)
        if move == curr:
            pos += len(pattern)
        elif move > curr:
            pos += move-curr
        else:
            pos += 6-curr + move
    return pos


def calc2(data):
    pattern = "roygbv"
    new_data = "r"*data.count("r")
    for p in pattern[1:][::-1]:
        new_data += p*data.count(p)
    pos = 0
    for c in new_data:
        curr = pos % len(pattern)
        move = pattern.index(c)
        if move == curr:
            pos += len(pattern)
        elif move > curr:
            pos += move-curr
        else:
            pos += 6-curr + move
    return pos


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
