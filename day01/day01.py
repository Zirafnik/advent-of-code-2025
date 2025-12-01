import os

filepath = os.path.abspath("day01/input.txt")
file = open(filepath)
data = file.read().splitlines()


def part1(data):
    idx = 50
    zeroCount = 0

    for rotation in data:
        clicks = int(rotation[1:])

        if rotation[0] == "L":
            idx -= clicks
        else:
            idx += clicks

        while not 0 <= idx <= 99:
            if idx < 0:
                idx += 99 + 1
            elif idx > 99:
                idx -= 99 + 1

        if idx == 0:
            zeroCount += 1

    return zeroCount


# More performant than part1, because we avoid the while loop with division & remainder calculations
def part2(data):
    idx = 50
    zeroCount = 0

    for rotation in data:
        total_clicks = int(rotation[1:])

        full_rotations = total_clicks // 100
        remainder_clicks = total_clicks % 100

        print(idx, rotation, zeroCount)

        prevIdx = idx

        if rotation[0] == "L":
            idx -= remainder_clicks
        else:
            idx += remainder_clicks

        if idx < 0:
            # If we start loop at 0 and go into negative we should not increment counter again
            if prevIdx != 0:
                zeroCount += 1
                print("We go past 0 to L")
            idx += 100
        elif idx > 99:
            zeroCount += 1
            idx -= 100
            print("We go past 0 to R")
        elif idx == 0:
            zeroCount += 1
            print("We land exactly at 0")

        zeroCount += full_rotations  # Add the full 360 turns

    return zeroCount


print(part1(data))
print(part2(data))
