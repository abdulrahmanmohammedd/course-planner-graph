import unittest
from planner import CoursePlanner

class TestCoursePlanner(unittest.TestCase):
    def test_valid_plan(self):
        cp = CoursePlanner()
        cp.add_prerequisite("Data Structures", "Programming 1")
        cp.add_prerequisite("Algorithms", "Data Structures")
        cp.add_prerequisite("OS", "Data Structures")
        plan = cp.get_study_plan()
        self.assertIsNotNone(plan)
        self.assertLess(plan.index("Programming 1"), plan.index("Data Structures"))
        self.assertLess(plan.index("Data Structures"), plan.index("Algorithms"))
        self.assertIsNone(cp.find_cycle())

    def test_cycle_detection(self):
        cp = CoursePlanner()
        cp.add_prerequisite("Course B", "Course A")
        cp.add_prerequisite("Course C", "Course B")
        cp.add_prerequisite("Course A", "Course C")
        self.assertIsNone(cp.get_study_plan())
        cycle = cp.find_cycle()
        self.assertIsNotNone(cycle)
        self.assertEqual(cycle[0], cycle[-1])

if __name__ == '__main__':
    unittest.main()