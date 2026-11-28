import unittest
from trajectory_regression_diff_bench import AgentTrajectory, compare_trajectory_suites, tool_edit_distance


class TestTrajectoryRegressionDiffBench(unittest.TestCase):
    def test_edit_distance_and_regression_detection(self):
        self.assertEqual(tool_edit_distance(["a", "b", "c"], ["a", "x", "c", "d"]), 2)
        b = [
            AgentTrajectory("t1", ["read", "edit", "test"], 400, True),
            AgentTrajectory("t2", ["read", "test"], 300, False),
        ]
        c = [
            AgentTrajectory("t1", ["read", "read", "edit", "test"], 800, False),
            AgentTrajectory("t2", ["read", "edit", "test"], 350, True),
        ]
        rep = compare_trajectory_suites(b, c)
        self.assertEqual(rep.regressions, ["t1"])
        self.assertEqual(rep.improvements, ["t2"])
        self.assertIn("t1", rep.bloated_tasks)


if __name__ == "__main__":
    unittest.main()
