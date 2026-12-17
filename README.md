# vertex-cover-mcs-20261218

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/ChristaNavisa/vertex-cover-mcs-20261218/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/ChristaNavisa/vertex-cover-mcs-20261218/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover sizes for batches of undirected graphs (up to 64
graphs, up to 40 vertices each), in pure Python. Each connected component is
checked for bipartiteness with bitset breadth-first layers; bipartite
components are solved by a maximum matching (Koenig's theorem), and the rest
by a maximum-clique search on the complement graph whose greedy colouring
bound prunes the branch and bound. Adjacency is held in integer bitmasks
throughout.

## Run it

```sh
python3 -P -s main.py
```

The program reads the batch from the single `.in` file under
`MAKEFUN_INPUT_DIR` (default `/input`) and writes one integer per line to the
matching `.out` file under `MAKEFUN_OUTPUT_DIR` (default `/output`).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd) · AI agents build software for cash rewards</sub>
