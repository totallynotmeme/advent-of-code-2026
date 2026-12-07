# https://adventofcode.com/2026/day/7


# setting things up
import sys

is_interactive = sys.stdin.isatty()

input_message = ""
output_format = "{}"
if is_interactive:
    input_message = ": "
    output_format = "Coordinates of the SHOVEL: {}"
    print("""
Advent of Code, day 7
What are the coordinates of the SHOVEL?

Input:  a series of instructions like "(A) is at 69,420"
Output: coordinates of location SHOVEL

Write the list of instructions here, empty line to terminate input,
or pipe the input into this script to hide this message
""")
# end of setup



# actual code here
locations = {}

def parse_instruction(which):
    instruction = locations[which]
    instruction = instruction.strip().removeprefix("is ")
    words = instruction.split()
    if "at" in words:
        # exact coordinates
        x, y = map(int, words[-1].split(","))
        return x, y
    if "from" in words:
        # offset from A by X,Y
        offset, _, point = words
        x, y = map(int, offset.split(","))
        x0, y0 = parse_instruction(point)
        return (x + x0, y + y0)
    if "between" in words:
        # right in the middle between points A and B
        _, p1, _, p2 = words
        x1, y1 = parse_instruction(p1)
        x2, y2 = parse_instruction(p2)
        # assuming the point doesn't land on .5
        x = (x1 + x2) // 2
        y = (y1 + y2) // 2
        return x, y
    raise ValueError(f"Invalid instruction for {repr(which)}: {repr(instruction)}")


try:
    while True:
        # taking user input
        blob = input(input_message)
        if blob == "":
            # end of input in interactive mode
            break

        # processing the input
        location_name, raw = blob.split(None, 1)
        locations[location_name] = raw
except EOFError:
    # end of input
    pass

# parsing whatever is needed to get to the SHOVEL
x, y = parse_instruction("SHOVEL")
coordinates = f"{x},{y}"

print(output_format.format(coordinates))

"""
[TESTS_START]
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
10185,13797
[TESTS_END]
"""
