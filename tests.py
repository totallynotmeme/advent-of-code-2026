#!/usr/bin/env python
# a script to easily test the solutions for Advent of Code.
# the script takes test cases from day*.py scripts from current directory,
# runs them and formats the results.
# if arguments are given, they're treated as files to test.
# example: ./tests.py day01.py day03.py day05.py
#
# all test cases are taken from adventofcode.com


from time import perf_counter as time
import sys
import os

files = [i for i in os.listdir() if i.startswith("day") and i.endswith(".py")]
files.sort()

args = sys.argv[1:]
is_blacklist = "-n" in args
if is_blacklist:
    args.remove("-n")

if args:
    if is_blacklist:
        files = [i for i in files if i not in args]
    else:
        files = [i for i in files if i in args]


def run_script(script_code, _, test_input):
    output_blob = []
    script_globals = {
        "_test_case_input": test_input.copy(),
        "_test_case_output_blob": output_blob,
    }
    exec(script_code, script_globals) # only doing this for my own code
    return "\n".join(output_blob)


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

    # injecting our own functions and pre-compiling the code
    code = """
def input(*a):
    if len(_test_case_input) == 0:
        raise EOFError()
    return _test_case_input.pop(0)

def print(*a, **kwa):
    _test_case_output_blob.append(" ".join(a))
"""
    code += raw_data
    code = code.replace("sys.stdin.isatty()", "False")
    code = compile(code, "_test_script.py", "exec")

    # some nice formatting
    tests_arr.append(f"{separator}{fname} ")
    separator = "\n"

    raw_data = raw_data.split("[TESTS_START]", 1)[1].split("[TESTS_END]", 1)[0]
    raw_data = raw_data.strip().split("\n\n")
    for test_case in raw_data:
        test_input, test_expected = test_case.rsplit("\n", 1)
        test_input = test_input.split("\n")
        tests_arr.append((run_script, (code, fname, test_input), test_expected))


write = lambda *a: print(*a, sep="", end="", flush=True)


def format_time(s):
    s *= 1000
    if s > 1:
        return f"{s:.2f}ms"
    # else: less than 1ms
    return f"~{s*1000:.2f}ns"


def run():
    count_passed = 0
    count_total = 0
    wrong_cases = []
    time_taken = {}
    for key, cases in tests.items():
        print(f"===== {key} =====")
        for case_ind, test_case in enumerate(cases):
            if type(test_case) is str:
                # separator
                write("\x1b[0m" + test_case)
                continue
            func, args, expected = test_case
            count_total += 1
            expected_error = False
            if isinstance(expected, type):
                if issubclass(expected, Exception):
                    expected_error = True

            try:
                start_t = time()
                actual = func(*args)
                end_t = time()
                actual_error = False
            except Exception as e:
                end_t = time()
                actual = e
                actual_error = True
            time_taken[(key, case_ind)] = end_t - start_t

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
        func, args, expected = tests[name][ind]
        case_time = format_time(time_taken[(name, ind)])
        print()
        print(f"{name} -> {func.__name__}{args[1:]}")
        print(f"expected: {expected}")
        print(f"     got: {actual}")
        print(f"      in: {case_time}")

    print(f"{count_passed}/{count_total} passed")
    if not wrong_cases:
        print("all tests passed!")

    slowest = "None (how.)"
    slowest_t = -1
    for (name, ind), t in time_taken.items():
        if t > slowest_t:
            func, args, expected = tests[name][ind]
            slowest = f"{name} -> {func.__name__}{args[1:]}"
            slowest_t = t
    print(f"slowest: {slowest} ({format_time(slowest_t)})")


run()
