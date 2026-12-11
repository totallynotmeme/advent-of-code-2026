# https://adventofcode.com/2026/day/11


# setting things up
import sys

is_interactive = sys.stdin.isatty()

input_message = ""
output_format = "{}"
if is_interactive:
    input_message = ": "
    output_format = "Final location ID: {}"
    print("""
Advent of Code, day 11
What location ID does the logistics software report for item number 2026?

Input:  a series of instructions, separated by newlines
Output: the result of execution, initializing acc as 2026

Write the list of instructions here, empty line to terminate input
or pipe the input into this script to hide this message
""")
# end of setup



# actual code here
def process_instruction(acc, instr):
    # handling the condition first
    if " if " in instr:
        instr, condition = instr.split(" if ", 1)
        # only 2 types: > and <
        _, sign, val = condition.split()
        val = int(val)
        # check for fails (if > and we get <=, the check failed. same for <)
        if sign == ">" and acc <= val:
            return acc
        if sign == "<" and acc >= val:
            return acc

    # parse the command itself
    # normalizing to either "NUMBER -" or "+ NUMBER".
    # there only 2 types: acc+X and X-acc, so this works
    instr = instr.strip("ac= ")
    # checking
    if instr.startswith("+"):
        val = instr.strip("+ ")
        return acc + int(val)
    elif instr.endswith("-"):
        val = instr.strip("- ")
        return int(val) - acc


acc = 2026

try:
    while True:
        # taking user input
        blob = input(input_message)
        if blob == "":
            break

        # processing the input
        acc = process_instruction(acc, blob.strip().lower())
except EOFError:
    # end of input
    pass

print(output_format.format(acc))

"""
[TESTS_START]
acc = acc + 1
2027

acc = 2000 - acc
-26

acc = 2000 - acc
acc = acc + 1026 if acc > -27
1000

acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
3545
[TESTS_END]
"""
