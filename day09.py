# https://adventofcode.com/2026/day/9


# setting things up
import sys

is_interactive = sys.stdin.isatty()

input_message = ""
output_format = "{}"
if is_interactive:
    input_message = ": "
    output_format = "Microseconds to print: {}"
    print("""
Advent of Code, day 9
How many microseconds would it take to print
a partially-repaired mainboard with as many traces as you can deduce?

Input:  A grid of characters (#.|-F7LJ)
Output: total time to print the partial reconsturction of the full mainboard

Write the list of rows here separated by newlines, empty line to terminate input,
or pipe the input into this script to hide this message
""")
# end of setup



# actual code here
base_time = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}
possibles = {
    # < ^ > v
    "<>": "-",
    "^v": "|",
    "<^": "J",
    "^>": "L",
    ">v": "F",
    "<v": "7",
}
to_right = set("-FL")
to_left = set("-7J")
to_up = set("|LJ")
to_down = set("|F7")
pos_factor = lambda x, y: 1 + y + x*1000
grid = []


layout_only = False
try:
    while True:
        # taking user input
        row = input(input_message)
        if row == "":
            # end of input in interactive mode
            break
        if row == "*test":
            # test mode: only generate layout
            layout_only = True
            break

        # processing the input
        grid.append(list(row))
except EOFError:
    # end of input
    pass

size_x = len(grid[0])
size_y = len(grid)


def do_iteration():
    did_something = False
    for y, row in enumerate(grid):
        for x, char in enumerate(row):
            if char != ".":
                continue

            forced_dir = ""
            possible_dir = ""

            if x > 0: # <
                to_check = grid[y][x-1]
                if to_check in to_right:
                    forced_dir += "<"
                elif to_check == ".":
                    possible_dir += "<"
            if y > 0: # ^
                to_check = grid[y-1][x]
                if to_check in to_down:
                    forced_dir += "^"
                elif to_check == ".":
                    possible_dir += "^"
            if x < size_x-1: # >
                to_check = grid[y][x+1]
                if to_check in to_left:
                    forced_dir += ">"
                elif to_check == ".":
                    possible_dir += ">"
            if y < size_y-1: # v
                to_check = grid[y+1][x]
                if to_check in to_up:
                    forced_dir += "v"
                elif to_check == ".":
                    possible_dir += "v"

            if len(possible_dir) == 2 and len(forced_dir) == 0:
                # only 2 possible directions
                did_something = True
                grid[y][x] = possibles[possible_dir]
                continue
            if len(forced_dir) == 2:
                # 2 forced directions
                did_something = True
                grid[y][x] = possibles[forced_dir]
                continue
            if len(forced_dir) == 1 and len(possible_dir) == 1:
                # mix: 1 forced and 1 available
                a = possible_dir + forced_dir
                b = forced_dir + possible_dir
                if a in possibles:
                    did_something = True
                    grid[y][x] = possibles[a]
                elif b in possibles:
                    did_something = True
                    grid[y][x] = possibles[b]
                #else: # oh well
    return did_something

while do_iteration():
    pass


if layout_only:
    # (DEBUG) only testing the layout-generating part of the script
    layout = " / ".join("".join(i) for i in grid)
    print(layout)
else:
    # actually calculating stuff
    total_time = 0
    for y, row in enumerate(grid):
        for x, char in enumerate(row):
            total_time += base_time.get(char, 0) * pos_factor(x, y)
    print(output_format.format(total_time))

"""
[TESTS_START]
...#..
......
F...F.
L..7..
......
...#..
*test
F-7#F7 / L..... / F..JF. / L..7.. / F..... / L-J#LJ

F-7
|#|
L-J
*test
F-7 / |#| / L-J

..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
*test
F7F-.....7 / |||F..|L.. / ..||FJL-.. / ...LJF-..J / L..7#L..-7 / F..JF-.F7| / |F7#L..||| / |||F...JLJ / ||||..---7 / LJLJL----J

...#..
......
F...F.
L..7..
......
...#..
290521

F-7
|#|
L-J
50104

..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
1853455
[TESTS_END]
"""
