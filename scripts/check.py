#!/usr/bin/env python3
"""Compile each standalone C example, then smoke-test selected programs."""
from pathlib import Path
import os
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
CASES = [
    ("Arrays/05_reverse.c", "", "Reversed array: 50 40 30 20 10"),
    ("Searching/01_binary_search.c", "", "Index = 3"),
    ("Recursion/01_factorial.c", "", "5! = 120"),
    ("Sorting/01_bubble_sort.c", "6\n3 -1 3 0 2 -5\n", "Sorted array: -5 -1 0 2 3 3"),
    ("Sorting/02_selection_sort.c", "5\n5 4 3 2 1\n", "Sorted array: 1 2 3 4 5"),
    ("Sorting/03_insertion_sort.c", "5\n1 2 3 4 5\n", "Sorted array: 1 2 3 4 5"),
    ("Sorting/04_merge_sort.c", "5\n5 -2 8 -2 0\n", "Sorted array: -2 -2 0 5 8"),
    ("Sorting/05_quick_sort.c", "5\n5 5 2 1 0\n", "Sorted array: 0 1 2 5 5"),
    ("Sorting/06_counting_sort.c", "6\n3 -2 0 -2 3 1\n", "Sorted array: -2 -2 0 1 3 3"),
    ("Sorting/06_counting_sort.c", "4\n7 7 7 7\n", "Sorted array: 7 7 7 7"),
    ("Stack/08_balanced_parentheses.c", "{[()]}\n", "Parentheses are balanced."),
    ("Stack/08_balanced_parentheses.c", "([)]\n", "Parentheses are not balanced."),
    ("Stack/08_balanced_parentheses.c", "", "No expression provided."),
    ("Stack/08_balanced_parentheses.c", "([{}])", "Parentheses are balanced."),
    ("Stack/08_balanced_parentheses.c", "a" * 97 + "()\n", "Parentheses are balanced."),
    ("Stack/08_balanced_parentheses.c", "()" * 49 + "a)\n", "Expression is too long (maximum 99 characters)."),
    ("Stack/12_next_greater_element.c", "4\n4 5 2 25\n", "Next greater elements: 5 25 25 -1"),
    ("Stack/13_stock_span.c", "7\n100 80 60 70 60 75 85\n", "Stock spans: 1 1 1 2 1 4 6"),
    ("Stack/12_next_greater_element.c", "4\n2 2 1 3\n", "Next greater elements: 3 3 3 -1"),
    ("Stack/12_next_greater_element.c", "abc\n", "Invalid number of elements.", 1),
    ("Stack/12_next_greater_element.c", "3\n4 x 2\n", "Invalid input.", 1),
    ("Stack/12_next_greater_element.c", "3\n4 5\n", "Invalid input.", 1),
    ("Stack/13_stock_span.c", "3\n20 20 20\n", "Stock spans: 1 2 3"),
    ("Stack/13_stock_span.c", "0\n", "Invalid number of days.", 1),
    ("Stack/13_stock_span.c", "3\n20 x 30\n", "Invalid input.", 1),
    ("Stack/13_stock_span.c", "3\n20 30\n", "Invalid input.", 1),
    ("Stack/14_largest_rectangle_histogram.c", "6\n2 1 5 6 2 3\n", "Largest rectangle area = 10"),
    ("Stack/14_largest_rectangle_histogram.c", "3\n2 2 2\n", "Largest rectangle area = 6"),
    ("Stack/14_largest_rectangle_histogram.c", "4\n0 0 0 0\n", "Largest rectangle area = 0"),
    ("Stack/14_largest_rectangle_histogram.c", "3\n2147483647 2147483647 2147483647\n", "Largest rectangle area = 6442450941"),
    ("Stack/14_largest_rectangle_histogram.c", "abc\n", "Invalid number of bars.", 1),
    ("Stack/14_largest_rectangle_histogram.c", "2\n4 -1\n", "Invalid bar height.", 1),
    ("Stack/14_largest_rectangle_histogram.c", "3\n4 5\n", "Invalid bar height.", 1),
    ("Stack/14_largest_rectangle_histogram.c", "2\n4 x\n", "Invalid bar height.", 1),
    ("Stack/16_celebrity_problem.c", "3\n0 1 0\n0 0 0\n0 1 0\n", "Celebrity is person 1."),
    ("Stack/16_celebrity_problem.c", "2\n0 1\n1 0\n", "No celebrity found."),
    ("Stack/16_celebrity_problem.c", "1\n1\n", "Celebrity is person 0."),
    ("Stack/16_celebrity_problem.c", "0\n", "Invalid number of people.", 1),
    ("Stack/16_celebrity_problem.c", "2\n0 1\n0 2\n", "Invalid relationship.", 1),
    ("Stack/16_celebrity_problem.c", "2\n0 1\n0\n", "Invalid relationship.", 1),
    ("Stack/16_celebrity_problem.c", "2\n0 x\n0 0\n", "Invalid relationship.", 1),
    ("Stack/24_sliding_window_average.c", "5\n1 2 3 4 5\n3\n", "Average of each window: 2.00 3.00 4.00"),
    ("Stack/24_sliding_window_average.c", "3\n-2147483648 2147483647 -2147483648\n1\n",
     "Average of each window: -2147483648.00 2147483647.00 -2147483648.00"),
    ("Stack/24_sliding_window_average.c", "3\n-2147483648 0 2147483647\n2\n",
     "Average of each window: -1073741824.00 1073741823.50"),
    ("Trees/01_binary_tree_traversal.c", "", "2 1 3"),
    ("Trees/02_binary_search_tree.c", "40\n", "Inorder: 20 30 40 50 60 70 80 Enter a key to search: 40 found in BST."),
    ("Trees/02_binary_search_tree.c", "50\n", "50 found in BST."),
    ("Trees/02_binary_search_tree.c", "25\n", "25 not found in BST."),
    ("Trees/02_binary_search_tree.c", "abc\n", "Invalid integer."),
    ("Trees/02_binary_search_tree.c", "999999999999999999999999\n", "Invalid integer."),
    ("Graphs/01_adjacency_matrix.c", "", "0 1 1 0\n1 0 1 1\n1 1 0 1\n0 1 1 0"),
    ("Graphs/02_breadth_first_search.c", "0\n", "BFS traversal: 0 1 2 3 4"),
    ("Graphs/02_breadth_first_search.c", "3\n", "BFS traversal: 3 1 4 0 2"),
    ("Graphs/02_breadth_first_search.c", "5\n", "BFS traversal: 5"),
    ("Graphs/02_breadth_first_search.c", "6\n", "Invalid starting vertex."),
    ("Graphs/02_breadth_first_search.c", "abc\n", "Invalid starting vertex."),
]


def normalized(s):
    return " ".join(s.split())


def main():
    sources = sorted(p for p in ROOT.glob("*/*.c") if p.is_file() and not p.parent.name.startswith("."))
    if not sources:
        raise SystemExit("No C source files found.")
    failures = []
    compiled = {}
    with tempfile.TemporaryDirectory() as temp:
        for i, path in enumerate(sources):
            rel = path.relative_to(ROOT).as_posix()
            out = Path(temp) / f"example-{i}"
            result = subprocess.run([os.environ.get("CC", "gcc"), "-std=c11", "-Wall", "-Wextra",
                                     "-pedantic", str(path), "-lm", "-o", str(out)],
                                    capture_output=True, text=True, timeout=30)
            if result.stderr:
                print(f"{rel}:\n{result.stderr}")
            if result.returncode:
                failures.append(f"Compilation failed: {rel}")
            else:
                compiled[rel] = out
        print(f"Compiled {len(compiled)}/{len(sources)} examples.")
        passed = 0
        # A fourth value specifies the expected exit code; otherwise expect success.
        for path, stdin, expected, *exit_codes in CASES:
            expected_exit = exit_codes[0] if exit_codes else 0
            if path not in compiled:
                failures.append(f"Cannot test {path}: not compiled")
                continue
            try:
                result = subprocess.run([str(compiled[path])], input=stdin, capture_output=True,
                                        text=True, timeout=3)
            except subprocess.TimeoutExpired:
                failures.append(f"Timed out: {path}")
                continue
            if result.returncode != expected_exit or normalized(expected) not in normalized(result.stdout):
                failures.append(f"Unexpected result for {path}: {result.stdout!r}, exit={result.returncode}")
            else:
                passed += 1
        print(f"Passed {passed}/{len(CASES)} smoke tests.")
    if failures:
        print("\n".join(failures))
        raise SystemExit(1)


if __name__ == "__main__":
    main()
