"""Canonical agent policy and website verification contracts."""

import subprocess
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class AgentConfigurationTests(unittest.TestCase):
    def test_agent_definitions_are_owned_by_boxferry(self) -> None:
        instructions = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn(
            "https://github.com/Strukturpiloten/boxferry/blob/main/AGENTS.md#agent-roles-and-verification",
            instructions,
        )
        self.assertFalse(any((ROOT / ".codex/agents").glob("*.toml")))
        config_path = ROOT / ".codex/config.toml"
        if config_path.is_file():
            config = tomllib.loads(config_path.read_text(encoding="utf-8"))
            self.assertTrue({"model", "model_reasoning_effort", "agents"}.isdisjoint(config))

    def test_workspace_authorization_and_agent_limits_are_bounded(self) -> None:
        instructions = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        authorization = instructions.split(
            "## Workspace scope and standing GitHub authorization", 1
        )[1].split("\n## ", 1)[0]
        repositories = [line for line in authorization.splitlines() if line.startswith("- ")]
        self.assertEqual(
            repositories,
            [
                "- `Strukturpiloten/boxferry`",
                "- `Strukturpiloten/compose-lens`",
                "- `Strukturpiloten/podman-lens`",
                "- `Strukturpiloten/quadlet-lens`",
                "- `Strukturpiloten/boxferry-website`",
                "- `Strukturpiloten/docker-lens`",
            ],
        )
        flattened = " ".join(instructions.split())
        for required in (
            "up to eight concurrent subagents plus the primary manager (nine agents in total)",
            "subject to the session's actual runtime limit",
            "Eight is a ceiling, not a target or eight distinct roles",
            "several subagents may use the same role for independent tasks",
            "Do not create nested agents to evade the limit",
            "Never run two writers in one checkout",
            "at most one complete gate or heavy runtime suite at a time across this workspace",
            "Do not work on or modify any repository outside this explicit allowlist",
            "For user-requested work within this scope",
            "may create issues, branches, commits, pushes, and pull requests and merge verified "
            "task-related pull requests without asking for renewed approval",
            "does not authorize unrelated backlog work, implementation of "
            "discussion-only proposals",
            "A later user instruction may narrow or revoke this permission",
            "ready, mergeable, independently reviewed, and has every required check successful",
            "exact-head safeguard; never bypass branch protection or use an administrator override",
            "synchronize local `main` with `origin/main`",
            "does not authorize releases, publication, deployment operations, or "
            "merging release/publication/deployment pull requests",
            "Subagents remain within their assigned task and checkout "
            "and must not perform those writes",
        ):
            self.assertIn(required, flattened)
        for obsolete in (
            "Use at most three subagents",
            "up to nine concurrent subagents",
            "Nine is a ceiling",
            "does not authorize a merge",
            "Merge only when the user explicitly authorizes",
        ):
            self.assertNotIn(obsolete, flattened)

    def test_gate_modes_and_failure_propagation(self) -> None:
        result = subprocess.run(
            ["bash", "scripts/test-check-all.sh"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
            timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
