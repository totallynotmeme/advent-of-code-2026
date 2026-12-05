# https://adventofcode.com/2026/day/1


# setting things up
import sys

is_interactive = sys.stdin.isatty()

input_message = ""
output_format = "{}"
if is_interactive:
    input_message = ": "
    output_format = "Product of 3 most common IDs: {}"
    print("""
Advent of Code, day 1

Analyze your list of IDs.
What do you get if you multiply together the three IDs which appear most often?


Input:  a stream of IDs (positive integers) separated by newlines
Output: the product of 3 IDs that appear most often

Write the list of IDs here and write an empty line to finish input,
or pipe the input into this script to hide this message
""")
# end of setup



# actual code here
from collections import Counter


list_of_ids = Counter()
try:
    while True:
        # taking user input
        this_id = input(input_message)
        if this_id == "":
            # end of input in interactive mode
            break
        # processing
        this_id = int(this_id)
        list_of_ids.update({this_id: 1})
except EOFError:
    # end of input
    pass

# taking 3 most common numbers from the counter
# (assuming there's no ties that could affect the result)
id_1, id_2, id_3 = list_of_ids.most_common(3)
# Counter.most_common() returns [(key, times_seen), ...] so we gotta extract the key
id_1 = id_1[0]
id_2 = id_2[0]
id_3 = id_3[0]
# math.
blob = id_1 * id_2 * id_3
print(output_format.format(blob))

"""
[TESTS_START]
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
186276
[TESTS_END]
"""
