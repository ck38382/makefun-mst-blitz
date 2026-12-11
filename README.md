# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ck38382/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ck38382/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast Python 3.13 minimum-spanning-tree solver (standard library only).
It reads the graph from the only file in `/input` and writes the MST total
weight — or `-1` when the graph is disconnected — to `/output/<id>.out`.

## Approach

Kruskal's algorithm, tuned for the contest shapes (up to 50,000 vertices
and 100,000 edges, weights up to 2^62 − 1, exact integer answer):

- Parse the whole file at C speed with `map(int, data.split())`.
- Pack each edge into a single integer, `(w << 32) | (u << 16) | v`
  (vertices fit in 16 bits), so the built-in sort orders edges by weight
  exactly while comparing plain ints instead of tuples — measurably
  faster than tuple edges on every benchmark shape, dense or sparse.
- Union-find with union by size and full path compression, inlined in
  the Kruskal loop; stop as soon as `n − 1` edges are taken.
- Loops and parallel edges need no special casing: a loop's ends always
  share a root, and parallel edges are considered in weight order.
- Prim's algorithm with a heap was benchmarked too and lost to Kruskal
  on all shapes, including the dense complete graph, so Kruskal runs
  unconditionally.

## Run

The grader mounts the test at `/input/<id>.in` and reads
`/output/<id>.out` (or hands over `MAKEFUN_INPUT_DIR` /
`MAKEFUN_OUTPUT_DIR`). Locally: `python3.13 main.py <input> <output>`.

Built for make.fun — join via https://make.fun/r/zbx5kpnn
