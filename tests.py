#!/usr/bin/env python
# a script to easily test the solutions for Advent of Code.
# the script takes test cases from day*.py scripts from current directory,
# runs them and formats the results.
# if arguments are given, they're treated as files to test.
# example: ./tests.py day01.py day03.py day05.py
#
# all test cases are taken from adventofcode.com


import subprocess
import sys
import os

files = [i for i in os.listdir() if i.startswith("day") and i.endswith(".py")]
files.sort()

if len(sys.argv) > 1:
    files = [i for i in files if i in sys.argv]


def run_script(script_name, text_input):
    process = subprocess.run(
        ["python", script_name],
        input = text_input,
        capture_output = True,
        text = True,
    )
    return process.stdout.removesuffix("\n")


tests_arr = [] # (func, (*args), {**kwargs}, expected)
tests = {"Advent of code 2026": tests_arr}
separator = "" # visual thingy

for fname in files:
    with open(fname, "r") as f:
        raw_data = f.read()

    if "[TESTS_START]" not in raw_data or "[TESTS_END]" not in raw_data:
        print(f"WARN: {fname} has no test cases. \
Make sure [TESTS_START] and [TESTS_END] flags are in place")
        tests_arr.append(f"\n{fname} (no tests defined)")
        continue

    # some nice formatting
    tests_arr.append(f"{separator}{fname} ")
    separator = "\n"

    raw_data = raw_data.split("[TESTS_START]", 1)[1].split("[TESTS_END]", 1)[0]
    raw_data = raw_data.strip().split("\n\n")
    for test_case in raw_data:
        test_input, test_expected = test_case.rsplit("\n", 1)
        tests_arr.append((run_script, (fname, test_input), {}, test_expected))


write = lambda *a: print(*a, sep="", end="", flush=True)


def run():
    count_passed = 0
    count_total = 0
    wrong_cases = []
    for key, cases in tests.items():
        print(f"===== {key} =====")
        for case_ind, test_case in enumerate(cases):
            if type(test_case) is str:
                # separator
                write("\x1b[0m" + test_case)
                continue
            func, args, kwargs, expected = test_case
            count_total += 1
            expected_error = False
            if isinstance(expected, type):
                if issubclass(expected, Exception):
                    expected_error = True

            try:
                actual = func(*args, **kwargs)
                actual_error = False
            except Exception as e:
                actual = e
                actual_error = True

            if expected_error == actual_error:
                if expected_error:
                    if isinstance(actual, expected):
                        count_passed += 1
                        write("\x1b[32m *")
                    else:
                        write("\x1b[33m /")
                        wrong_cases.append((key, case_ind, actual))
                elif expected == actual:
                    count_passed += 1
                    write("\x1b[32m +")
                else:
                    write("\x1b[31m -")
                    wrong_cases.append((key, case_ind, actual))
            elif expected_error:
                write("\x1b[35m ?")
                wrong_cases.append((key, case_ind, actual))
            else:
                write("\x1b[35m !")
                wrong_cases.append((key, case_ind, actual))
        print("\x1b[0m")

    print()
    for name, ind, actual in wrong_cases:
        func, args, kwargs, expected = tests[name][ind]
        print()
        print(f"{name} -> {func.__name__}{args}{kwargs}")
        print(f"expected: {expected}")
        print(f"     got: {actual}")

    print(f"{count_passed}/{count_total} passed")
    if not wrong_cases:
        print("all tests passed!")


run()
