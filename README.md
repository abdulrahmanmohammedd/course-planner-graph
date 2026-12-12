# Course Planner (Topological Sort & Cycle Detection)

University Course Prerequisite Planner built using Directed Acyclic Graphs (DAGs). Uses Kahn's Algorithm for $O(V + E)$ topological ordering and 3-color DFS to detect and report circular dependencies.

## Project Structure
- `planner.py`: `CoursePlanner` class implementing Kahn's topological sort and DFS cycle path extraction.
- `main.py`: CS curriculum scheduling demo, cycle detection demo, and scalability benchmark up to $V = 100,000$ courses.
- `test_planner.py`: Unit tests verifying valid prerequisite ordering and cycle detection.
- `REPORT.md`: Analytical report covering problem formulation, complexity analysis, empirical results, and reflection.

## How to Run
    python test_planner.py
    python main.py# Course Planner (Topological Sort & Cycle Detection)

University Course Prerequisite Planner built using Directed Acyclic Graphs (DAGs). Uses Kahn's Algorithm for $O(V + E)$ topological ordering and 3-color DFS to detect and report circular dependencies.

## Project Structure
- `planner.py`: `CoursePlanner` class implementing Kahn's topological sort and DFS cycle path extraction.
- `main.py`: CS curriculum scheduling demo, cycle detection demo, and scalability benchmark up to $V = 100,000$ courses.
- `test_planner.py`: Unit tests verifying valid prerequisite ordering and cycle detection.
- `REPORT.md`: Analytical report covering problem formulation, complexity analysis, empirical results, and reflection.

## How to Run
    python test_planner.py
    python main.py