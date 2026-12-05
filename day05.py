# https://adventofcode.com/2026/day/5


# setting things up
import sys

is_interactive = sys.stdin.isatty()

input_message = ""
output_format = "{}"
if is_interactive:
    input_message = "Buttons: "
    output_format = "Sum of possible numbers: {}"
    print("""
Advent of Code, day 5

Considering just the buttons on the Elves' fancy microwave,
what is the sum of every number reachable in at most three button presses?

Input:  buttons in the form "[A] [*A] [/A] [A->B] [oct] [bksp]"
Output: sum of all numbers you can get in at most 3 presses (starting at 0)

Write the list of buttons here in one line,
or pipe the input into this script to hide this message
""")
# end of setup



# actual code here

# the only two functions that don't have a variable number
func_backspace = lambda x: x[:-1] or "0"
func_oct = lambda x: f"{int(x):o}"

def raw_to_func(raw):
    raw = raw.strip("[]")
    # a number will be passed into the function as string
    if raw == "bksp":
        return func_backspace
    if raw == "oct":
        return func_oct
    # some janky parsing
    if raw.startswith("*"):
        # miltiplies by A
        A = int(raw[1:])
        return lambda x: str(int(x) * A)
    if raw.startswith("/"):
        # divides by A (rounds down)
        A = int(raw[1:])
        return lambda x: str(int(x) // A)
    if "->" in raw:
        # replaces all A's with B's
        A, B = raw.split("->")
        return lambda x: x.replace(A, B)
    # no matches: probably just [A] (appends A to value)
    # (!!! if the value is 0, it's replaced with A)
    A = raw
    return lambda x: (x + A) if x != "0" else A


raw_buttons = input(input_message).split()
functions = [raw_to_func(i) for i in raw_buttons]

current_vals = ["0"]
seen_vals = set() # of ints

for iteration in range(3):
    new_vals = []
    for value in current_vals:
        new_vals.extend(func(value) for func in functions)
    current_vals = new_vals
    seen_vals.update(map(int, new_vals))


blob = sum(seen_vals)
print(output_format.format(blob))

"""
[TESTS_START]
[9] [*9] [/2] [1->9] [oct] [bksp]
4268
[TESTS_END]
"""
