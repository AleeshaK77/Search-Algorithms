# Pathfinding Analysis: Time and Space Complexity in State-Space Search

This project implements and benchmarks four foundational search algorithms. The primary focus is observing how heuristic information and memory constraints influence the efficiency and feasibility of finding optimal solutions in a 2D grid environment.

## Project Architecture

*   **`maze.py`**: Defines the state space and the transition model.
*   **`node.py`**: Bookkeeping for the search tree (state, parent, $g(n)$, $h(n)$, and $f(n)$).
*   **`heuristics.py`**: Implements Manhattan Distance as a consistent heuristic.
*   **`bfs.py`**: Uninformed Breadth-First Search.
*   **`astar.py`**: Optimal Informed Search.
*   **`idastar.py`**: Iterative-Deepening A*.
*   **`smastar.py`**: Simplified Memory-Bounded A*.
*   **`benchmark.py`**: Comparative analysis suite.

---

##  Theoretical Background

### 1. Breadth-First Search (BFS)
BFS is an instance of general graph-search in which the **shallowest** unexpanded node is chosen for expansion. This is achieved using a FIFO queue for the frontier.
*   **Completeness**: BFS is complete; if the shallowest goal node is at some finite depth $d$, it will eventually be found.
*   **Optimality**: Technically optimal if path cost is a non-decreasing function of depth (e.g., unit step costs).
*   **Complexity**: 
    *   **Time**: $b + b^2 + b^3 + \dots + b^d = O(b^d)$
    *   **Space**: $O(b^d)$, dominated by the size of the frontier. Every node generated remains in memory.

### 2. A* Search
A* extends search paths from the root using a heuristic $f(n) = g(n) + h(n)$. It is **optimally efficient** for any given consistent heuristic; no other optimal algorithm is guaranteed to expand fewer nodes.
*   **Complexity**: Time complexity is $O(b^{\epsilon d})$, where $\epsilon$ is the relative error of the heuristic. 
*   **Limitation**: Because it keeps all generated nodes in memory, A* usually runs out of space long before it runs out of time.

### 3. Iterative-Deepening A* (IDA*)
IDA* reduces memory requirements by adapting iterative deepening to the heuristic context. Instead of a depth limit, it uses an **$f$-cost cutoff**. 
*   **Space**: $O(d)$, linear in the solution depth.
*   **Trade-off**: It avoids the overhead of maintaining a sorted queue but may visit the same states multiple times across iterations.

### 4. Simplified Memory-Bounded A* (SMA*)
SMA* utilizes all available memory to improve on IDA*. It proceeds like A* until memory is full, at which point it drops the **worst leaf node** (the one with the highest $f$-value). 
*   **Back-up**: SMA* backs up the value of the forgotten node to its parent. The ancestor of a forgotten subtree knows the quality of the best path in that subtree and only regenerates it when all other paths look worse.
*   **Completeness/Optimality**: Complete if the shallowest goal node depth $d$ is less than the memory size. Optimal if the optimal solution is reachable.
*   **Thrashing**: If memory is too restrictive, the algorithm may delete and regenerate the same optimal branches repeatedly, causing node expansion counts to spike.

---

## Performance Benchmarking

Benchmark results on a 10x10 maze (Solution Depth $d = 19$):

| Algorithm | Path Length | Nodes Expanded | Max Memory (Nodes) | Time (ms) |
| :--- | :---: | :---: | :---: | :---: |
| **BFS** | 19 | 36 | 41 | 0.24 |
| **A\*** | 19 | 30 | 37 | 0.12 |
| **IDA\*** | 19 | 31 | 19 | 0.18 |
| **SMA\*** (Limit: 50) | 19 | 38 | 33 | 0.24 |
| **SMA\*** (Limit: 25) | 19 | 38 | 25 | 0.24 |


### The "Thrashing" Case
During development, setting the SMA* memory limit too close to $d$ (e.g., memory limit = 20) resulted in a massive spike in node expansions (reaching **>815,000**). This occurs because the algorithm is forced to discard nodes on the optimal solution path to explore alternatives, only to find those alternatives are inferior, requiring the regeneration of the original path from the root.

---

##  Execution

To run the benchmark suite and see these metrics in action:
```bash
python benchmark.py
