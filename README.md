<div align="center">

<img src="assets/banner.svg" alt="DSA in C by Amrit Raj" width="100%" />

[![C examples](https://github.com/amritraj08oct-droid/dsa-in-c/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/amritraj08oct-droid/dsa-in-c/actions/workflows/check.yml)
![Language](https://img.shields.io/badge/Language-C-8b5cf6)
[![Source index](https://img.shields.io/badge/Source-index-5b426e)](docs/INDEX.md)

**A practical learning collection for Data Structures & Algorithms in C.**

[Browse all programs](docs/INDEX.md) · [Study notes](docs/STUDY-GUIDE.md) · [Visualizer source](docs/index.html) · [Contribute](CONTRIBUTING.md)

</div>

## 🟣 Repository progress

<img src="assets/progress.svg" width="100%" alt="Actual C file counts by topic folder" />

The inventory automatically refreshes when C files change on the main branch. It counts source files, not unique solved problems or mastered topics.

## 🟣 Explore topics

| Topic | What to practice |
| :--- | :--- |
| ▸ [Arrays](Arrays/) | Traversal, insertion, deletion, reversal and rotation |
| ▸ [Searching](Searching/) | Binary search, including recursive variants |
| ▸ [Sorting](Sorting/) | Bubble, selection, insertion, merge, quick and counting sort |
| ▸ [Recursion](Recursion/) | Factorial and Fibonacci |
| ▸ [Linked lists](Linked-List/) | Node insertion, deletion and reversal |
| ▸ [Stacks](Stack/) | LIFO, expression conversion, monotonic stacks and sliding windows |
| ▸ [Queues](Queue/) | FIFO, circular queues, deque and priority queues |
| ▸ [Trees](Trees/) | Inorder traversal and binary search tree insertion/search |
| ▸ [Graphs](Graphs/) | Adjacency matrix representation and breadth-first search (BFS) |

[Full source index with clickable filenames →](docs/INDEX.md)

## 🟣 Run a program

Each C example is a standalone program. Install GCC, clone this repository, and compile one file at a time.

```bash
git clone https://github.com/amritraj08oct-droid/dsa-in-c.git
cd dsa-in-c
gcc -std=c11 -Wall -Wextra Sorting/01_bubble_sort.c -o bubble
./bubble
```

On Windows PowerShell, use `-o bubble.exe` and run `./bubble.exe` (or `.\bubble.exe`).

Example input for bubble sort:

```text
5
5 1 4 2 8
```

Expected result: `Sorted array: 1 2 4 5 8`

## 🟣 Interactive DSA Visualizer

Learn by stepping through bubble sort and binary search, or manipulating a stack, queue and linked list. The visualizer is a standalone HTML document: open [docs/index.html](docs/index.html) locally after cloning the repository. No server or dependencies are needed. To host it via GitHub Pages, choose **Settings → Pages → Deploy from a branch → main → /docs**.

## 🟣 Code quality

GitHub Actions compiles the standalone C files on pushes and pull requests, runs selected input/output smoke tests, and checks the visualizer logic. Compile success does not guarantee correctness for every edge case. Existing examples are learning exercises, not production libraries.

Run the same checks locally:

```bash
python3 scripts/check.py
node scripts/check-visualizer.js
python3 scripts/update-progress.py
```

## 🟣 Learning roadmap

- Review arrays, searching, sorting and complexity.
- Practice recursion, linked lists, stacks and queues.
- Extend tree and graph examples with traversal and search.
- Explore strings, hashing, heaps, greedy algorithms and dynamic programming.

## 🟣 About

Created as a learning repository by [Amrit Raj](https://github.com/amritraj08oct-droid), a B.Tech CSE student at Sister Nivedita University.

**Learn. Implement. Test. Repeat.**
