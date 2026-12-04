import time

import requests

day = 4
part1 = True
part2 = True
testing = True
active = True
timings = True

test_data = """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""

test_data2 = """
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""

test_ans1 = 16
test_ans2 = 16

def parse(indata):
    data_rows = indata.split("\n")
    data = [row for row in data_rows if row]
    return data


def calc(data):
    ans = 0
    for d in data:
        matches = []
        for i, c in enumerate(d):
            if c != "?":
                matches.append((i, c))
        length = 1
        ok = False
        while not ok:
            ok = True
            pattern = ["?"]*length
            for m in matches:
                if pattern[m[0] % length] != "?":
                    if pattern[m[0] % length] != m[1]:
                        length += 1
                        ok = False
                        break
                else:
                    pattern[m[0] % length] = m[1]
        ans += len(pattern)
    return ans


def calc2(data):
    barcode = "".join(data)
    ans = 0
    matches = []
    for i, c in enumerate(barcode):
        if c != "?":
            matches.append((i, c))
    length = 1
    ok = False
    while not ok:
        ok = True
        pattern = ["?"]*length
        for m in matches:
            if pattern[m[0] % length] != "?":
                if pattern[m[0] % length] != m[1]:
                    length += 1
                    ok = False
                    break
            else:
                pattern[m[0] % length] = m[1]
    return len(pattern)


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
