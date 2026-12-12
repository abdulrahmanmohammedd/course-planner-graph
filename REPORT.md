# Project 3 Report: Course Planner (Graph Algorithms)

## 1. Problem & Method
Academic curriculum planning requires ordering courses such that every prerequisite is completed before its dependent course. We modeled courses and prerequisites as a directed graph $G = (V, E)$, where a directed edge $u \to v$ indicates that course $u$ is a prerequisite for course $v$. We implemented:
1. **Kahn's Algorithm (BFS Topological Sort):** Tracks in-degrees of all vertices and iteratively schedules courses with `in_degree == 0`.
2. **DFS Cycle Detection:** Uses 3-state coloring (`0 = unvisited`, `1 = visiting`, `2 = visited`) with parent pointers to detect back-edges and reconstruct the exact circular prerequisite path when no valid schedule exists.

## 2. Complexity Analysis

| Algorithm | Time Complexity | Space Complexity | Purpose |
| :--- | :---: | :---: | :--- |
| **Kahn's Topological Sort** | $O(V + E)$ | $O(V + E)$ | Generates valid course sequence (or detects cycle if `len(order) < V`) |
| **DFS Cycle Detection** | $O(V + E)$ | $O(V)$ | Finds back-edge and extracts the exact cycle path |

## 3. Experimental Results
We benchmarked Kahn's Topological Sort on synthetic sparse DAGs ($E = 2V - 3$) scaling from $V = 1,000$ to $V = 100,000$ courses:

| Courses ($V$) | Prerequisites / Edges ($E$) | Total Vertices + Edges ($V + E$) | Execution Time |
| :--- | :---: | :---: | :---: |
| **1,000** | 1,997 | 2,997 | 0.00049s |
| **10,000** | 19,997 | 29,997 | 0.00530s |
| **50,000** | 99,997 | 149,997 | 0.06347s |
| **100,000** | 199,997 | 299,997 | 0.08530s |

## 4. Conclusion & Reflection
* **Key Observation:** Increasing graph size $100\times$ (from $1,000$ to $100,000$ courses) scaled runtime almost linearly ($\approx 174\times$, from `0.00049s` to `0.08530s`), matching theoretical $O(V + E)$ linear-time complexity and processing nearly $300,000$ vertices and edges in under $0.09$ seconds.
* **Cycle Diagnostics:** Simply returning "invalid" when topological sort fails is unhelpful in real registration systems; pairing Kahn's algorithm with DFS back-edge reconstruction pinpointed the exact dependency loop (`Algorithms -> Compilers -> Discrete Math -> Algorithms`).
* **Next Steps:** Group courses into parallel **semesters** (level-by-level BFS layers) subject to a maximum credit-hour cap per semester.