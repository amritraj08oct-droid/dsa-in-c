# DSA study guide

Use these summaries alongside the linked C implementations. Space below means **auxiliary space**, excluding the input array unless stated otherwise.

| Example | Approach | Time | Auxiliary space |
| --- | --- | --- | --- |
| [Array reversal](../Arrays/05_reverse.c) | Swap symmetric elements from both ends | O(n) | O(1) |
| [Binary search](../Searching/01_binary_search.c) | Repeatedly halve a sorted search interval | O(log n) | O(1) |
| [Bubble sort](../Sorting/01_bubble_sort.c) | Compare neighbors and swap; stop if no swap occurs | Best O(n), worst O(n²) | O(1) |
| [Selection sort](../Sorting/02_selection_sort.c) | Find the minimum of the unsorted suffix | O(n²) | O(1) |
| [Insertion sort](../Sorting/03_insertion_sort.c) | Shift larger elements and insert the key | Best O(n), worst O(n²) | O(1) |
| [Merge sort](../Sorting/04_merge_sort.c) | Split, independently sort, merge using a temporary buffer | O(n log n) | O(n) |
| [Quick sort](../Sorting/05_quick_sort.c) | Partition around the last element and recurse | Average O(n log n), worst O(n²) | Average O(log n), worst O(n) |
| [Factorial](../Recursion/01_factorial.c) | n × factorial(n−1), base case n ≤ 1 | O(n) | O(n) |
| [Balanced parentheses](../Stack/08_balanced_parentheses.c) | Push openers, pop and compare closers | O(n) | O(n) |
| [Next greater element](../Stack/12_next_greater_element.c) | Scan right-to-left using a monotonic stack | O(n) | O(n) |
| [Stock span](../Stack/13_stock_span.c) | Keep indices of previous greater prices | O(n) | O(n) |
| [Sliding window average](../Stack/24_sliding_window_average.c) | Subtract outgoing element, add incoming element | O(n) | O(1) |
| [Inorder traversal](../Trees/01_binary_tree_traversal.c) | Recursively visit left, root, right | O(n) | O(h), height h |
| [Adjacency matrix](../Graphs/01_adjacency_matrix.c) | Represent each possible vertex pair with a matrix entry | O(V²) to print matrix | O(1) extra; representation O(V²) |

## Walkthroughs

**Binary search:** On `[10, 20, 30, 40, 50]`, find 40. First midpoint is index 2 (30), so discard indices 0–2. Next midpoint is index 3 (40): result `Index = 3`. Requires ascending input.

**Bubble sort:** For `[5, 1, 4, 2, 8]`, compare adjacent elements. The first pass produces `[1, 4, 2, 5, 8]`; repeat until ordered. Expected result `1 2 4 5 8`.

**Stack:** Last in, first out (LIFO). Push 10, push 20, then pop: 20 is removed and 10 remains. Check for empty stack before popping.

**Queue:** First in, first out (FIFO). Enqueue 10, enqueue 20, then dequeue: 10 is removed and 20 remains.

**Linked list:** A node stores data and a pointer to the next node. Insert at the head by linking the new node to the old head, then updating the head pointer. Free a deleted node after updating links.

**Monotonic stack:** For next greater element, `[4, 5, 2, 25]` yields `[5, 25, 25, -1]`. Each element is pushed and popped at most once.

These are algorithm explanations, not a proof that every repository program handles arbitrary or malformed input. Use bounded sample inputs and review integer overflow and allocation failure where relevant.
