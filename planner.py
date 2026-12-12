from collections import defaultdict, deque

class CoursePlanner:
    def __init__(self):
        self.graph = defaultdict(list)
        self.courses = set()

    def add_course(self, course):
        self.courses.add(course)

    def add_prerequisite(self, course, prereq):
        """To take `course`, you must first complete `prereq` (prereq -> course)."""
        self.courses.add(course)
        self.courses.add(prereq)
        self.graph[prereq].append(course)

    def get_study_plan(self):
        """Returns a valid topological order using Kahn's Algorithm, or None if a cycle exists."""
        in_degree = {c: 0 for c in self.courses}
        for u in self.graph:
            for v in self.graph[u]:
                in_degree[v] += 1

        queue = deque(sorted([c for c in self.courses if in_degree[c] == 0]))
        order = []

        while queue:
            curr = queue.popleft()
            order.append(curr)
            for neighbor in sorted(self.graph[curr]):
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)

        if len(order) != len(self.courses):
            return None
        return order

    def find_cycle(self):
        """Detects and returns a cycle path using DFS (0=unvisited, 1=visiting, 2=visited)."""
        state = {c: 0 for c in self.courses}
        parent = {}

        def dfs(u):
            state[u] = 1
            for v in self.graph[u]:
                if state[v] == 1:
                    cycle = [v, u]
                    curr = u
                    while curr != v and curr in parent:
                        curr = parent[curr]
                        cycle.append(curr)
                    return cycle[::-1]
                if state[v] == 0:
                    parent[v] = u
                    res = dfs(v)
                    if res:
                        return res
            state[u] = 2
            return None

        for course in sorted(self.courses):
            if state[course] == 0:
                res = dfs(course)
                if res:
                    return res
        return None