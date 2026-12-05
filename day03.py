# https://adventofcode.com/2026/day/3


# setting things up
import sys

is_interactive = sys.stdin.isatty()

input_message = ""
output_format = "{}"
if is_interactive:
    input_message = ": "
    output_format = "Amount of squares: {}"
    print("""
Advent of Code, day 3

Analyze your map of all the trees in the area.
How many squares does the map contain?


Input:  a 2d matrix of characters, either # or . (tree or no tree)
Output: amount of squares (evenly spaced corners)

Write the map of trees here, empty line to terminate input
or pipe the input into this script to hide this message
""")
# end of setup



# actual code here
x_size = -1 # will be set during input (assuming rectangle map)
y_size = 0

squares = 0
map_data = set() # tree positions

while True:
    try:
        line = input(input_message)
    except EOFError:
        # end of piped input
        break
    if line == "": # end of user input
        break
    
    if x_size == -1:
        x_size = len(line)
    elif len(line) != x_size: # invalid non-rectangle map
        raise ValueError(f"The map has to be a rectangle! (got {len(line)} chars when determined {x_size=})")
    
    # scanning for trees
    this_row = []
    this_x = 0
    while "#" in line:
        offset = line.index("#") + 1
        this_x += offset
        line = line[offset:]
        this_row.append(this_x-1)
        map_data.add((this_x-1, y_size)) # y_size not changing since we're on one row
    
    if y_size == 0:
        # can't have any squares at this point bleh
        y_size += 1
        continue
    
    # checking for squares. every tree is the bot-right anchor of a new square
    # this is O(trees_per_row^2) but tbh i'm doing this for fun so who cares.
    for ind, right_x_pos in enumerate(this_row):
        for left_x_pos in this_row[:ind]:
            square_size = right_x_pos - left_x_pos + 2
            # checking if other corners are trees
            top_y_pos = y_size - square_size + 2
            # print(f"checking {left_x_pos}-{right_x_pos} at y={top_y_pos}")
            if (right_x_pos, top_y_pos) not in map_data:
                continue
            if (left_x_pos, top_y_pos) not in map_data:
                continue
            # okay, the square actually exists. cool
            squares += 1
            # print(f"found a square at x={left_x_pos}-{right_x_pos}, top_y={top_y_pos}")
    
    y_size += 1

# print(sorted(map_data))

print(output_format.format(squares))
# all test cases viewable online seems to pass, so SURELY this one works.

"""
[TESTS_START]
#...#
.....
.....
.....
#...#
1

.#..#
.....
.....
.#..#
.....
1

.....
.....
.##..
.##..
.....
1

#.###
.##.#
##.##
.#.#.
.##.#
1

#..#
.##.
.##.
#..#
2

#...#
.....
..#.#
.....
#.#.#
2

#...#..
.......
..#...#
.......
#...#..
.......
..#...#
2

.##..
.##.#
.....
#.##.
..##.
2

#.#.#
.....
#.#.#
.....
#.#.#
5

#####
#####
#####
#####
#####
30
[TESTS_END]
"""
