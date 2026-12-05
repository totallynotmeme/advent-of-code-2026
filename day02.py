# https://adventofcode.com/2026/day/2


# setting things up
import sys

is_interactive = sys.stdin.isatty()

input_message = ""
output_format = "{}"
if is_interactive:
    input_message = "Robot program: "
    output_format = "Distance traveled: {}"
    print("""
Advent of Code, day 2

Starting at a red waypoint,
what distance would the program cause the robot to travel?
# waypoint pattern: roygbvroygbvroygbvroygbv...
# starting position ^


Input:  a string consisting of characters 'roygbv'
Output: distance traveled by the robot

Input the program given to the robot,
or pipe the input into this script to hide this message
""")
# end of setup



# actual code here
pattern = "roygbv"

program = input(input_message)
program = program.strip().lower() # basic filtering just to be safe
# quick input validation
if len(set(program) | set(pattern)) != len(set(pattern)):
    raise ValueError(f"Invalid input (allowed characters: {repr(pattern)})")


current_pos = 0
visible = pattern # simulating what waypoints the robot can see
cycle_length = len(pattern)

# running the program
for i in program:
    steps = visible.index(i)
    if steps == 0: # edge case - actually move to next waypoint
        current_pos += cycle_length
        # visible waypoints don't change
        continue
    current_pos += steps
    # rotate the 'list' of visible waypoints
    visible = visible[steps:] + visible[:steps]

print(output_format.format(current_pos))

"""
[TESTS_START]
obbvb
16

roygbv
11

vbgyor
30

vvvvvv
35
[TESTS_END]
"""
