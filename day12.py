# https://adventofcode.com/2026/day/12


# setting things up
import sys

is_interactive = sys.stdin.isatty()

input_message = ""
output_format = "{}"
if is_interactive:
    input_message = ": "
    output_format = "Fewest steps required: {}"
    print("""
Advent of Code, day 12
what is the fewest steps required to get from any empty space
in the leftmost column to any empty space in the rightmost column?

(note: this is BY FAR the spaghettiest solution i've written)

Input:  schematics of rooms, each room separated with 2 empty lines
Output: the fewest steps required to get from < to > after 8 expansions

Paste the schematics of the workshop here, 3 empty lines to terminate input,
or pipe the input into this script to hide this message
""")
# end of setup



# actual code here
possible_paths = [
    ">>", ">^", ">v",
    "vv", "v<", "v>",
    "<<", "<^", "<v",
    "^^", "^<", "^>",
]
# assuming the entrance/exit point is in the center of the wall
dir_pos = {
    "<": (0, 2),
    ">": (4, 2),
    "^": (2, 0),
    "v": (2, 4),
}
dir_offsets = {
    "<": (-1, 0),
    ">": (1, 0),
    "^": (0, -1),
    "v": (0, 1),
}
dir_reverse = {">": "<", "^": "v", "v": "^", "<": ">"}


class Room: # you know shit is real when you have to write a class
    table = {}
    def __init__(self, recursive, mundane, _directions=None):
        if _directions is not None:
            self._special = True
            self.directions = _directions
            return
        self._special = False
        # some pre-parsing
        self.recursive = {}
        self.mundane = {}
        recursive = recursive.split("\n")
        mundane = mundane.split("\n")
        for y in range(5):
            for x in range(5):
                self.recursive[(x, y)] = recursive[y][x]
                self.mundane[(x, y)] = mundane[y][x]

        self.schema = self.mundane
        self.directions = {}
        self.computed_dirs = {}

    def compute(self):
        if self._special:
            return
        for dir_from, dir_to in possible_paths:
            # pre-setting this in case the search fails
            self.computed_dirs[dir_from + dir_to] = float("inf")
            # running depth-first search
            start = dir_pos[dir_reverse[dir_from]]
            # print(f"starting search {dir_from}{dir_to} at {start}")
            start_steps_map = Room.table[self.schema[start]].directions
            goal = dir_pos[dir_to]
            to_check = [
                (start, exit_dir, start_steps_map[dir_from + exit_dir])
                for exit_dir in "<>^v"
                if exit_dir != dir_reverse[dir_from]
            ]
            while to_check:
                pos, exit_dir, steps = to_check.pop(0)
                if steps == float("inf"):
                    # nah
                    continue
                if pos == goal and exit_dir == dir_to:
                    # ooh found it
                    # print(f"found path to {goal} in {steps} steps")
                    self.computed_dirs[dir_from + dir_to] = steps
                    break
                off_x, off_y = dir_offsets[exit_dir]
                new_pos = (pos[0] + off_x, pos[1] + off_y)
                if not 0 <= new_pos[0] < 5 or not 0 <= new_pos[1] < 5:
                    # oops fell off the map
                    continue
                new_steps_map = Room.table[self.schema[new_pos]].directions
                for new_dir in "<>^v":
                    if new_dir == dir_reverse[exit_dir]:
                        # no immediate turn-arounds
                        continue
                    cost = new_steps_map[exit_dir + new_dir]
                    if cost == float("inf"):
                        # nah x2
                        continue
                    to_check.append((new_pos, new_dir, steps + cost))

    def apply_iteration(self, iter):
        if self._special:
            return
        self.directions.update(self.computed_dirs)
        self.schema = self.recursive

    def create(blob):
        name, recursive, mundane = blob.split("\n\n")
        name = name.split()[1].strip("\":")
        roo = Room(recursive, mundane)
        Room.table[name] = roo
        return roo


# pre-defined room symbols (. and #)
Room.table["."] = Room(0, 0, _directions={
    i: 1 for i in possible_paths
})
Room.table["#"] = Room(0, 0, _directions={
    i: float("inf") for i in possible_paths
})


try:
    empty_lines = 0
    blob = []
    while True:
        # taking user input
        line = input(input_message)
        if line == "" or line == "-":
            blob.append("")
            empty_lines += 1
            if empty_lines == 2:
                Room.create("\n".join(blob).strip())
                blob.clear()
            elif empty_lines == 3:
                # end of input
                break
            continue
        empty_lines = 0

        # processing the input
        blob.append(line)
except EOFError:
    # end of input
    Room.create("\n".join(blob).strip())
    pass


for i in range(10): # 8 recursives, 1 mundane, and 1 off-by-one
    for room in Room.table.values():
        room.compute()
        room.apply_iteration(i)

steps = Room.table["T"].directions[">>"] # from left edge to right edge
steps -= 1 # another off-by-one :sob:
print(output_format.format(steps))

"""
[TESTS_START]
Room "T":
-
92tt9
2929t
TTt2T
ttt29
99t9t
-
##.##
##..#
..#..
#...#
##.##
-
-
Room "t":
-
t9tt9
9t2tt
t9t9t
tt22t
9tt29
-
##.##
##..#
..#..
#..##
##.##
-
-
Room "9":
-
92229
ttt9t
t2ttt
t9t29
9tt9t
-
##.##
###.#
..#..
#.###
##.##
-
-
Room "2":
-
92299
222t2
222t2
9t222
29229
-
##.##
#..##
..#..
##..#
##.##
19472200
[TESTS_END]
"""
