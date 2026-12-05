# https://adventofcode.com/2026/day/4


# setting things up
import sys

is_interactive = sys.stdin.isatty()

input_message = ""
output_format = "{}"
if is_interactive:
    input_message = ": "
    output_format = "Total instructions: {}"
    print("""
Advent of Code, day 4

What is the total number of required instructions?
(to reprint each barcode in the list)

Input:  a list of barcodes, characters 'roygbv' or ? for unknown
Output: the minimum amount of instructions needed

Write the list here, empty line to terminate input
or pipe the input into this script to hide this message
""")
# end of setup



# actual code here
instructions = 0

while True:
    try:
        line = input(input_message)
    except EOFError:
        # end of piped input
        break
    if line == "": # end of user input
        break

    # getting all trivial cases out of the way first.
    if len(set(line.replace("?", ""))) <= 1:
        # print("only one (or no) color, need just one instruction")
        instructions += 1
        continue
    # this is really not the most efficient solution, but it works soooo
    for length in range(2, len(line)):
        # try to "wrap" the barcode into itself. as in:
        # a?? ?b? ??c  becomes
        #>a??
        #>?b?
        #>??c
        for i in range(length):
            chunk = line[i::length]
            if len(set(chunk.replace("?", ""))) >= 2: # color collision
                break
        else:
            # this one seems to work
            instructions += length
            # print(f"found solution for {length=}")
            break

# and it just works woah
print(output_format.format(instructions))

"""
[TESTS_START]
rgbrgbrgbr
3

?rv
2

o??v???y
5

??bg?v??
4

??b?????
1

???
1

rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
16
[TESTS_END]
"""
