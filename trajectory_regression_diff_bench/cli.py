"""CLI for Trajectory Regression Diff Bench."""
import argparse
import json
from .core import AgentTrajectory, compare_trajectory_suites


def main():
    parser = argparse.ArgumentParser(description="Diff baseline vs candidate agent trajectories")
    parser.add_argument("--bloat", type=float, default=1.5)
    args = parser.parse_args()

    b = [AgentTrajectory("t1", ["read", "test"], 500, True)]
    c = [AgentTrajectory("t1", ["read", "grep", "read", "test"], 900, True)]
    rep = compare_trajectory_suites(b, c, bloat_threshold_ratio=args.bloat)
    print(json.dumps(rep.__dict__, indent=2))


if __name__ == "__main__":
    main()
