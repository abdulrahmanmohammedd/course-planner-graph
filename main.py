import time
from planner import CoursePlanner

def demo_cs_curriculum():
    print("=== CS Curriculum Course Planner ===")
    cp = CoursePlanner()
    prereqs = [
        ("Data Structures", "Intro to Programming"),
        ("Algorithms", "Data Structures"),
        ("Algorithms", "Discrete Math"),
        ("Operating Systems", "Data Structures"),
        ("Operating Systems", "Computer Architecture"),
        ("Database Systems", "Data Structures"),
        ("Compilers", "Algorithms"),
        ("Machine Learning", "Algorithms"),
        ("Machine Learning", "Linear Algebra"),
    ]
    for course, pre in prereqs:
        cp.add_prerequisite(course, pre)

    plan = cp.get_study_plan()
    print("Valid Semester Order:")
    for idx, c in enumerate(plan, 1):
        print(f"  {idx}. {c}")

    print("\n=== Testing Circular Prerequisite (Cycle) ===")
    cp.add_prerequisite("Discrete Math", "Compilers")
    if cp.get_study_plan() is None:
        cycle = cp.find_cycle()
        print("Error: Circular dependency detected!")
        print("Cycle path:", " -> ".join(cycle))

def benchmark_graph():
    print("\n=== Performance Benchmark (DAG Topological Sort) ===")
    for n in [1000, 10000, 50000, 100000]:
        cp = CoursePlanner()
        for i in range(n - 1):
            cp.add_prerequisite(f"C{i+1}", f"C{i}")
            if i + 2 < n:
                cp.add_prerequisite(f"C{i+2}", f"C{i}")

        t0 = time.perf_counter()
        plan = cp.get_study_plan()
        elapsed = time.perf_counter() - t0
        print(f"Courses (V)={n:<7} | Edges (E)={2*n-3:<7} | Topo Sort Time: {elapsed:.5f}s")

if __name__ == '__main__':
    demo_cs_curriculum()
    benchmark_graph()