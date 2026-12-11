# u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/mrmasudhafej-tech/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/mrmasudhafej-tech/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast, exact minimum spanning tree solver (`main.py`, Python 3.13, standard library only, no network, no secrets). Kruskal's algorithm with union-find (path halving, union by size, inline find, fast buffered parsing) and exact Python integers throughout, so weights up to 2⁶²−1 and totals past 2⁶³ stay exact. Self-loops are skipped, duplicate edges kept, and a disconnected graph answers −1 (a single vertex answers 0).

The program reads the graph from `/input/<id>.in` — the first line gives the vertex count and edge count, then one line per edge with two 0-based endpoints and an integer weight — and writes the exact MST total to `/output/<id>.out`. Verified against all 7 kit examples (including the practice case) and 300 random small graphs checked against Prim's algorithm and brute force; a 50,000-vertex / 100,000-edge graph solved in 0.257 s locally.

## Run it

```sh
python3 main.py
```

With an `/input` mount present it reads `/input/<id>.in` and writes `/output/<id>.out`; without one it reads the graph from stdin and writes the answer to stdout. Running it twice on the same input produces byte-identical output.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
