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
| [Infix to postfix](../Stack/04_infix_to_postfix.c) | Output operands and use an operator stack to handle precedence and parentheses | O(n) | O(n) |
| [Postfix evaluation](../Stack/05_postfix_evaluation.c) | Push digits and apply each binary operator to the top two values | O(n) | O(n) |
| [Balanced parentheses](../Stack/08_balanced_parentheses.c) | Push openers, pop and compare closers | O(n) | O(n) |
| [Next greater element](../Stack/12_next_greater_element.c) | Scan right-to-left using a monotonic stack | O(n) | O(n) |
| [Stock span](../Stack/13_stock_span.c) | Keep indices of previous greater prices | O(n) | O(n) |
| [Largest rectangle in histogram](../Stack/14_largest_rectangle_histogram.c) | Keep indices of nondecreasing bar heights in a stack | O(n) | O(n) |
| [Celebrity problem](../Stack/16_celebrity_problem.c) | Eliminate candidates pairwise, then verify the survivor | O(n) after reading O(n²) matrix | O(n) stack beyond matrix |
| [Sliding window average](../Stack/24_sliding_window_average.c) | Subtract outgoing element, add incoming element | O(n) | O(1) |
| [Inorder traversal](../Trees/01_binary_tree_traversal.c) | Recursively visit left, root, right | O(n) | O(h), height h |
| [Binary search tree](../Trees/02_binary_search_tree.c) | Insert smaller keys left and larger keys right; search by comparison | O(h), worst O(n) | Insert O(h), iterative search O(1) |
| [Adjacency matrix](../Graphs/01_adjacency_matrix.c) | Represent each possible vertex pair with a matrix entry | O(V²) to print matrix | O(1) extra; representation O(V²) |
| [Breadth-first search](../Graphs/02_breadth_first_search.c) | Visit reachable vertices level by level using a queue and visited flags | O(V²) with adjacency matrix | O(V) |

## Walkthroughs

**Binary search:** On `[10, 20, 30, 40, 50]`, find 40. First midpoint is index 2 (30), so discard indices 0–2. Next midpoint is index 3 (40): result `Index = 3`. Requires ascending input.

**Bubble sort:** For `[5, 1, 4, 2, 8]`, compare adjacent elements. The first pass produces `[1, 4, 2, 5, 8]`; repeat until ordered. Expected result `1 2 4 5 8`.

**Stack:** Last in, first out (LIFO). Push 10, push 20, then pop: 20 is removed and 10 remains. Check for empty stack before popping.

**Queue:** First in, first out (FIFO). Enqueue 10, enqueue 20, then dequeue: 10 is removed and 20 remains.

**Linked list:** A node stores data and a pointer to the next node. Insert at the head by linking the new node to the old head, then updating the head pointer. Free a deleted node after updating links.

**Infix to postfix:** Convert `5*(6+2)-8/4` to `562+*84/-`. Output each operand immediately; hold operators on the stack until their precedence or a closing parenthesis requires popping. The current example accepts single-character operands and no spaces. For a chain of exponentiation operators, mathematical right-associativity requires a separate rule; the current implementation pops equal precedence, so avoid chained `^` in this example.

**Postfix evaluation:** For `562+*84/-`, first push 5, 6, and 2. The `+` combines 6 and 2 into 8; `*` combines 5 and 8 into 40. Push 8 and 4, then `/` produces 2; the final `-` gives `38`. Pop the right operand first and the left operand second, especially for subtraction and division. The current example uses single-digit operands and integer arithmetic; use valid expressions with no division by zero or overflow.

**Balanced parentheses:** Scan from left to right, ignoring non-bracket characters. In `{[()]}`, push `{`, `[`, and `(`, then match and pop each in reverse order. The stack is empty at the end, so the expression is balanced. In `([)]`, the `)` does not match the top of the stack (`[`), so the expression is rejected. A closing bracket with no opener, or an opener left on the stack at the end, is also invalid. The C example accepts up to 99 characters and rejects a long line rather than silently checking only its prefix.

**Monotonic stack:** For next greater element, `[4, 5, 2, 25]` yields `[5, 25, 25, -1]`. Scan right to left and remove values that are smaller than or equal to the current value. The top is the nearest strictly greater value, or the result is `-1` if the stack is empty. For `[2, 2, 1, 3]`, the result is `[3, 3, 3, -1]`; an equal value is not greater. Each element is pushed and popped at most once. The example accepts 1 to 100 elements and requires valid in-range integers.

**Stock span:** For prices `[100, 80, 60, 70, 60, 75, 85]`, the spans are `1 1 1 2 1 4 6`. Each span counts consecutive days ending today whose prices are no greater than today's price. At price 75, pop the indices for 60 and 70; the nearest remaining greater price is 80 at index 1, so the span is `5 - 1 = 4`. Equal prices are popped too: `[20, 20, 20]` gives `1 2 3`. If no greater price remains, the span is `i + 1`. The C example accepts 1 to 100 days; enter valid integers.

**Largest rectangle in histogram:** For heights `[2, 1, 5, 6, 2, 3]`, the largest area is `10` (height 5 across indices 2 and 3). Maintain a stack of indices whose heights are nondecreasing. When a shorter bar arrives, pop taller bars; each popped height forms a rectangle from the index after the new stack top (or index 0 when empty) to the position before the current bar. Its width is `i - stack[top] - 1`, or `i` when the stack is empty. A virtual bar of height 0 at the end flushes positive heights. Each index is pushed and popped at most once. Accept 1 to 100 nonnegative, in-range integer heights; calculate area in `long long` to accommodate rectangles beyond 32-bit integer limits.

**Celebrity problem:** A celebrity knows nobody else, but everyone else knows them. For the matrix `[[0,1,0],[0,0,0],[0,1,0]]`, person 1 is the celebrity (indices start at 0). Pop two candidates `a` and `b`: if `a` knows `b`, discard `a`; otherwise discard `b`. No eliminated candidate can be the celebrity. Finally check the survivor against every other person; it is possible that no celebrity exists. Ignore the diagonal (self-relationships). The example accepts 1 to 100 people with matrix entries exactly 0 or 1. The elimination and verification take O(n) time, but reading the matrix takes O(n²) time and the matrix uses O(n²) storage.

**Sliding window average:** For `[2, -1, 5, 4, 0]` with window size `k = 3`, the initial sum is 6, giving `2.00`. Slide one position by removing 2 and adding 4: the sum is 8, giving `2.67`. Next remove -1 and add 0: the sum is 9, giving `3.00`. There are `n - k + 1` windows. When `k = 1`, each average is the corresponding element; when `k = n`, there is just one average. The example accepts `1 <= n <= 100` and `1 <= k <= n`. It computes the initial sum once, then updates it in constant time per window. Use a `long long` running sum and widen an operand before subtracting two `int` values, so their difference cannot overflow a 32-bit `int` before it is added to the sum. Cast the sum to `double` before division to preserve fractional averages.

**Binary search tree:** Insert `50, 30, 70, 20, 40, 60, 80, 30`. The second 30 is ignored. Inorder traversal gives `20 30 40 50 60 70 80`. Searching for 40 follows 50 → 30 → 40; searching for 25 follows 50 → 30 → 20 → a missing right child. A balanced tree gives O(log n) search, but a skewed tree can require O(n). Free the nodes after use.

**Breadth-first search (BFS):** Start at vertex 0 in the sample graph. The queue initially holds 0. After visiting 0, enqueue 1 and 2; then 1 adds 3 and 2 adds 4. The traversal is `0 1 2 3 4`. Mark neighbors as visited when enqueuing, not when removing them, to prevent repeated entries in cycles. Vertex 5 is isolated; starting at 5 visits only 5. An adjacency list can reduce whole-graph BFS time to O(V + E), where E is the number of edges.

These are algorithm explanations, not a proof that every repository program handles arbitrary or malformed input. Use bounded sample inputs and review integer overflow and allocation failure where relevant.
