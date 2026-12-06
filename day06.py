# https://adventofcode.com/2026/day/6


# setting things up
import sys

is_interactive = sys.stdin.isatty()

input_message = ""
output_format = "{}"
if is_interactive:
    input_message = ": "
    output_format = "ID of the light in the middle: {}"
    print("""
Advent of Code, day 6
Analyze the wire connections described in the instruction manual.
What is the ID of the light which is exactly in the middle of the grid?

Input:  list of connections in the form '(ID)-(CON1)[,(CON2), ...]'
Output: ID of the light right in the middle of the grid

(assuming the grid is 3x3, so there's only 1 light with 4 connections)
((and assuming there are enough connections given in the input))

Write the list of connections here, empty line to terminate input,
or pipe the input into this script to hide this message
""")
# end of setup



# actual code here
connections = {}
try:
    while True:
        # taking user input
        blob = input(input_message)
        if blob == "":
            # end of input in interactive mode
            break

        # processing the input
        light_id, light_cons = blob.split("-", 1)
        light_cons = light_cons.split(",")

        # populating the connections dictionary
        if light_id not in connections:
            connections[light_id] = set()
        for other_light in light_cons:
            if other_light not in connections:
                connections[other_light] = set()

        # adding both A->B and B->A connections
        connections[light_id].update(light_cons)
        for other_light in light_cons:
            connections[other_light].update({light_id})
except EOFError:
    # end of input
    pass


# trying to find the light with 4 connections.
# it should be one and only one in a 3x3 grid
for light_id, light_cons in connections.items():
    if len(light_cons) == 4:
        break
else:
    # we went through all lights and none of them had 4 connections
    raise ValueError(f"Couldn't find a light ID with 4 connections. \
Make sure the input is valid and there are only orthogonal connections")


print(output_format.format(light_id))

"""
[TESTS_START]
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
6

5-7,6,2
3-1
9-2,4
6-9,8
7-8
8-3
1-4,6
6
[TESTS_END]
"""
