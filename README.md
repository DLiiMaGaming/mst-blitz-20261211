# Minimum Spanning Tree Blitz solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/DLiiMaGaming/mst-blitz-20261211/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/DLiiMaGaming/mst-blitz-20261211/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum-spanning-tree total weight (or `-1` when disconnected) for
graphs up to 50,000 vertices and 100,000 edges with weights below 2^62,
in pure Python 3.13 standard library.

`main.py` reads the single graph in `/input/<id>.in` and writes the answer
to `/output/<id>.out`.

Approach: parse the integer stream with the C scanner behind
`json.loads` (separators translated to commas) for large inputs, order
edges by sorting indices keyed on the weight list, then Kruskal with
iterative union-find (path halving, union by size), loop skipping, and
early exit once the tree is complete. Each choice was benchmarked
against the obvious alternatives (tuple sort, packed-integer keys,
byte-string weights, `map(int, split())` parsing) on synthetic graphs
shaped like the disclosed tests.

Entry for the make.fun competition "Minimum Spanning Tree Blitz:
Fastest Solver Wins".
