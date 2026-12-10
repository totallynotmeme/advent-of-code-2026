# https://adventofcode.com/2026/day/10


# setting things up
import sys

is_interactive = sys.stdin.isatty()

input_message = ""
output_format = "{}"
if is_interactive:
    input_message = ": "
    output_format = "Product of minimum moves taken: {}"
    print("""
Advent of Code, day 10
For each region, determine the minimum number of instructions required
to move every robot in that region into its own shelter.
What do you get if you multiply these values together?

Input:  multiple grids of characters (.#@S), separated by empty lines
Output: product of the minimum amount of moves taken for each region

Write the input here, two empty lines in a row to terminate input,
or pipe the input into this script to hide this message
""")
# end of setup



# actual code here
grid = []
robots = []
prod_of_moves = 1

# offsets for directions (right, down, left, up)
directions = (
    (0, 1),
    (1, 0),
    (0, -1),
    (-1, 0),
)


def digest_region():
    # assuming rectangle grid, each @-S pair is separated with a wall,
    # and that there's a 1-tile # padding between the grid and main area
    total_moves = 0
    for x, y in robots:
        searchers = [(x, y, 1)]
        while searchers:
            x, y, depth = searchers.pop(0) # depth-first search
            # grid[y][x] = "\x1b[2m" + str(depth%10) + "\x1b[0m"
            grid[y][x] = "~" # don't go here again
            for ox, oy in directions: # looping through all directions
                new_x = x + ox
                new_y = y + oy
                char = grid[new_y][new_x]
                if char == ".":
                    searchers.append((new_x, new_y, depth+1))
                elif char == "S":
                    # found it!
                    total_moves += depth
                    # print(f"taken {depth} moves")
                    searchers.clear() # don't search anything else
                    break
        # print(*["".join(i) for i in grid], sep="\n")
    return total_moves


try:
    while True:
        # taking user input
        blob = input(input_message)
        if blob == "" or blob == "-": # "-" to handle tests
            # end of region
            if len(grid) == 0:
                # actuall end of input
                break
            this_moves = digest_region()
            if is_interactive:
                print(f"Region accepted: {this_moves} moves taken")
            prod_of_moves *= this_moves
            grid.clear()
            robots.clear()
            continue

        # processing the input
        y = len(grid)
        grid.append(list(blob.strip().upper()))
        # pre-caching robot positions
        while "@" in blob:
            x = blob.index("@")
            blob = blob.replace("@", "!", 1)
            robots.append((x, y))
except EOFError:
    # end of input
    prod_of_moves *= digest_region()

print(output_format.format(prod_of_moves))

"""
[TESTS_START]
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################
28

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################
36

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
48

###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################
-
#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################
-
#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
48384
[TESTS_END]
"""
