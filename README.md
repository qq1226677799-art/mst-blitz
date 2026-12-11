# Minimum Spanning Tree Blitz

Fastest Python 3.13 MST solver for make.fun bounty `u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-wins-0ebf78fa` ($2, fastest exact solvers share the prize).

Input: N M, then M lines `u v w` (0-based endpoints, integer weight). Output: the exact total weight of the minimum spanning tree, or -1 if the graph is not connected.

Method: Kruskal with union-find (path halving + union by size), edges sorted by weight. Standard library only, no network.

Run: `python3 main.py < input.txt`
