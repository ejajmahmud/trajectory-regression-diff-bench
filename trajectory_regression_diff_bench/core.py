"""Computes tool-call edit distance, cost/token deltas, and pass regressions."""
from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class AgentTrajectory:
    task_id: str
    tool_calls: List[str]
    tokens: int
    passed: bool


@dataclass
class SuiteDiffReport:
    matched_tasks: int
    regressions: List[str]
    improvements: List[str]
    avg_tool_edit_distance: float
    token_delta_pct: float
    bloated_tasks: List[str] = field(default_factory=list)


def tool_edit_distance(a: List[str], b: List[str]) -> int:
    m, n = len(a), len(b)
    dp = list(range(n + 1))
    for i in range(1, m + 1):
        prev = dp[0]
        dp[0] = i
        for j in range(1, n + 1):
            cur = dp[j]
            if a[i - 1] == b[j - 1]:
                dp[j] = prev
            else:
                dp[j] = 1 + min(prev, dp[j], dp[j - 1])
            prev = cur
    return dp[n]


def compare_trajectory_suites(
    baseline: List[AgentTrajectory],
    candidate: List[AgentTrajectory],
    bloat_threshold_ratio: float = 1.5,
) -> SuiteDiffReport:
    base_map: Dict[str, AgentTrajectory] = {t.task_id: t for t in baseline}
    cand_map: Dict[str, AgentTrajectory] = {t.task_id: t for t in candidate}
    shared_ids = sorted(set(base_map) & set(cand_map))

    regressions: List[str] = []
    improvements: List[str] = []
    bloated: List[str] = []
    edit_dists: List[int] = []
    base_toks = 0
    cand_toks = 0

    for tid in shared_ids:
        b = base_map[tid]
        c = cand_map[tid]
        base_toks += b.tokens
        cand_toks += c.tokens
        edit_dists.append(tool_edit_distance(b.tool_calls, c.tool_calls))
        if b.passed and not c.passed:
            regressions.append(tid)
        elif not b.passed and c.passed:
            improvements.append(tid)
        if b.tokens > 0 and (c.tokens / b.tokens) >= bloat_threshold_ratio:
            bloated.append(tid)

    avg_ed = sum(edit_dists) / len(edit_dists) if edit_dists else 0.0
    tok_delta = ((cand_toks - base_toks) / base_toks * 100.0) if base_toks > 0 else 0.0
    return SuiteDiffReport(
        matched_tasks=len(shared_ids),
        regressions=regressions,
        improvements=improvements,
        avg_tool_edit_distance=round(avg_ed, 3),
        token_delta_pct=round(tok_delta, 2),
        bloated_tasks=bloated,
    )
