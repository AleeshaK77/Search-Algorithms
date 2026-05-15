# Pathfinding Analysis: Time and Space Complexity in State-Space Search

This project implements and benchmarks four foundational search algorithms — BFS, A\*, IDA\*, and SMA\* — on a 2D grid environment. The primary objective is to characterize how heuristic information and memory constraints influence solution optimality, node expansion counts, and practical feasibility. Theoretical complexity predictions are validated against empirical benchmarks on mazes of varying difficulty.

---

## Project Architecture

| Module | Responsibility |
| :--- | :--- |
| `maze.py` | State space definition and transition model |
| `node.py` | Search tree nodes encapsulating state, parent pointer, and cost components $g(n)$, $h(n)$, $f(n)$ |
| `heuristics.py` | Manhattan distance as a consistent admissible heuristic |
| `bfs.py` | Uninformed breadth-first search |
| `astar.py` | Optimal informed search |
| `idastar.py` | Iterative-deepening A\* |
| `smastar.py` | Simplified memory-bounded A\* |
| `benchmark.py` | Comparative analysis suite |

---

## Theoretical Background

### Breadth-First Search

BFS is an instance of general graph-search in which the shallowest unexpanded node is always selected for expansion, achieved via a FIFO frontier queue. The goal test is applied at node *generation* rather than at selection; consequently, any subsequently discovered path to a state already in the frontier or explored set is discarded, since it cannot be shallower than the existing one.

**Completeness.** BFS is complete: if a goal node exists at finite depth $d$, it will be found after generating all nodes at shallower depths.

**Optimality.** BFS is optimal when path cost is a non-decreasing function of depth — most commonly, when all actions have uniform cost.

**Complexity.** Consider a uniform tree with branching factor $b$. The root generates $b$ nodes; each generates $b$ more, yielding $b^2$ at depth 2; and so on. For a solution at depth $d$, the total nodes generated in the worst case are

$$b + b^2 + b^3 + \cdots + b^d = O(b^d).$$

Space complexity is $O(b^d)$, dominated by the frontier: $O(b^{d-1})$ nodes reside in the explored set and $O(b^d)$ in the frontier. Every generated node remains in memory.

---

### A\* Search

A\* extends search paths using $f(n) = g(n) + h(n)$, where $g(n)$ is the path cost from the root and $h(n)$ is a consistent admissible heuristic estimate of the cost to the goal. Among all optimal algorithms that extend paths from the root using the same heuristic information, A\* is **optimally efficient**: no such algorithm is guaranteed to expand fewer nodes, since any algorithm that does not expand all nodes with $f(n) < C^*$ risks missing the optimal solution.

**Complexity.** For problems with constant step costs, complexity is analysed via the *relative error* of the heuristic, $\epsilon \equiv (h^* - h)/h^*$, where $h^*$ is the true cost from the root to the goal. Under a tree-structured state space with a single goal, the time complexity of A\* is $O(b^{\epsilon d})$, where $d$ is the solution depth. This follows from the absolute-error bound $O(b^\Delta)$ with $\Delta \equiv h^* - h$; for constant step costs, $\Delta = \epsilon h^* = \epsilon d$. Since $O(b^{\epsilon d}) = O((b^\epsilon)^d)$, the effective branching factor is $b^\epsilon$. For most practical heuristics, $\epsilon$ is constant or growing, so time complexity remains exponential in $d$.

In graph-structured state spaces with many near-optimal goals, there can be exponentially many states satisfying $f(n) < C^*$ even under a bounded absolute error, and the search can be led astray from the optimal path at a cost proportional to the number of goals within a factor $\epsilon$ of the optimal cost.

**Limitation.** Because A\* retains all generated nodes in memory, it typically exhausts available space long before time becomes a bottleneck.

---

### Iterative-Deepening A\* (IDA\*)

IDA\* reduces the memory requirements of A\* by adapting iterative deepening to the heuristic context. Rather than a depth cutoff, each iteration uses an $f$-cost threshold; at the start of each new iteration, the cutoff is set to the smallest $f$-cost that exceeded the previous threshold. IDA\* avoids the overhead of maintaining a sorted priority queue, making it practical for many problems with unit step costs.

**Space complexity.** $O(d)$ — linear in the solution depth.

**Trade-off.** States may be visited multiple times across iterations, incurring redundant node expansions absent in A\*.

---

### Simplified Memory-Bounded A\* (SMA\*)

SMA\* utilises all available memory, proceeding identically to A\* until the memory limit is reached. At that point, it cannot add a new node without dropping an existing one. SMA\* always drops the **worst leaf** — the leaf with the highest $f$-value — and backs up that value to the pruned node's parent. The ancestor of a forgotten subtree thereby retains the quality of the best path through that subtree, and regenerates it only when all other paths appear worse. As Russell & Norvig (2010) note, if all leaf nodes share the same $f$-value, SMA\* expands the *newest* best leaf and deletes the *oldest* worst leaf to prevent selecting the same node for both operations simultaneously.

**Completeness.** SMA\* is complete provided the shallowest goal depth $d$ is less than the memory limit. If no reachable solution exists within memory, it returns the best solution attainable.

**Optimality.** SMA\* is optimal if an optimal solution is reachable; otherwise it returns the best reachable solution.

**Thrashing.** When the memory limit approaches $d$, SMA\* may be forced to discard nodes on the optimal solution path to explore alternatives, find those alternatives inferior, and regenerate the original path from the root — causing node expansion counts to spike dramatically (see §Benchmarks).

---

## Benchmarks

Results on a representative 10×10 maze (solution depth $d = 19$) are reported below; full benchmark results across additional configurations are reproducible via `benchmark.py`. Node expansion counts and peak memory usage are reported as single-run measurements; timing is recorded in milliseconds.

| Algorithm | Path Length | Nodes Expanded | Peak Memory (nodes) | Time (ms) |
| :--- | :---: | :---: | :---: | :---: |
| BFS | 19 | 36 | 41 | 0.24 |
| A\* | 19 | 30 | 37 | 0.12 |
| IDA\* | 19 | 31 | 19 | 0.18 |
| SMA\* (limit = 50) | 19 | 38 | 33 | 0.24 |
| SMA\* (limit = 25) | 19 | 38 | 25 | 0.24 |

A\* achieves the fewest node expansions among all algorithms, consistent with its optimal efficiency guarantee. IDA\* matches near-A\* expansion counts while using memory linear in $d$, confirming the theoretical space advantage at the cost of repeated state visits. Both SMA\* configurations find the optimal path and, at this maze scale, the tighter memory limit (25 nodes) does not force pruning along the optimal path — hence identical expansion counts across both settings.

### Thrashing

Setting the SMA\* memory limit to 20 — within one node of $d$ — produced a pathological expansion count exceeding 815,000. This confirms the theoretical prediction: when memory is insufficient to hold the optimal path simultaneously with the nodes required to demonstrate its optimality, SMA\* enters a cycle of pruning and regenerating the same branches, yielding superlinear growth in node expansions relative to unconstrained A\*.

---

## Reproduction

```bash
python benchmark.py
```

---

## References

Russell, S., & Norvig, P. (2010). *Artificial Intelligence: A Modern Approach* (3rd ed.). Prentice Hall.
