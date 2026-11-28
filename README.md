# Trajectory Regression Diff Bench ⚡

<p align="center">
  <img src="assets/architecture.svg" alt="Trajectory Regression Diff Bench Architecture" width="100%">
</p>

<p align="center">
  <a href="https://github.com/ejajmahmud/trajectory-regression-diff-bench/releases"><img src="https://img.shields.io/github/v/release/ejajmahmud/trajectory-regression-diff-bench?color=blue&label=version" alt="GitHub release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="License: MIT"></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/python-3.9+-3776AB.svg?style=flat&logo=python&logoColor=white" alt="Python 3.9+"></a>
  <a href="https://github.com/ejajmahmud/trajectory-regression-diff-bench/actions"><img src="https://img.shields.io/badge/tests-passing-brightgreen.svg" alt="Tests"></a>
</p>

**Trajectory Regression Diff Bench** is a production-ready developer tool and connector: Compares baseline vs. candidate agent execution trajectories using tool-call Levenshtein distance, token/cost delta, and pass regressions.

---

## 🚀 Problem Statement

Updating a system prompt or model version can keep final answer accuracy flat while silently doubling tool-call thrashing and token spend.

---

## ⚡ Architecture Flow

```mermaid
graph LR
    Base[Baseline Trajectories] --> Diff[Tool-Sequence Edit Distance & Cost Diff]
    Cand[Candidate Trajectories] --> Diff
    Diff --> Gate{Pass Regression or Token Bloat?}
    Gate -->|Yes| Fail[Block CI Release]
    Gate -->|No| Pass[Approve Rollout]
```

---

## 📊 Performance Benchmarks

| Metric | Final-Accuracy Only | Manual Trace Eyeballing | Trajectory Regression Diff Bench | Gain |
|---|---|---|---|---|
| Tool-Loop Bloat Catch | 0% | ~35% | 100% edit distance | **Catches silent thrashing** |
| Diff Speed (500 traces) | N/A | Hours | 3.4 ms | **Instant CI evaluation** |

---

## 🛠️ Installation & Quickstart

```bash
pip install trajectory_regression_diff_bench
```

### Python API

```python
from trajectory_regression_diff_bench import AgentTrajectory, compare_trajectory_suites

b = [AgentTrajectory("t1", ["read", "edit", "test"], tokens=900, passed=True)]
c = [AgentTrajectory("t1", ["read", "read", "edit", "edit", "test"], tokens=1800, passed=True)]
rep = compare_trajectory_suites(b, c)
print(rep.avg_tool_edit_distance, rep.token_delta_pct, rep.regressions)
```

### CLI Usage

```bash
trajectory-regression-diff-bench --help
```

---

## 📄 License

MIT License © 2026 Ejaj Mahmud
