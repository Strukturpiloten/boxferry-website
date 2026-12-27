"""Repository-local agent roles and complete check-only gate contracts."""

import subprocess
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class AgentConfigurationTests(unittest.TestCase):
    def test_primary_and_bounded_defaults(self) -> None:
        config = tomllib.loads((ROOT / ".codex/config.toml").read_text(encoding="utf-8"))
        self.assertEqual(config["model"], "gpt-6-sol")
        self.assertEqual(config["model_reasoning_effort"], "xhigh")
        self.assertTrue(config["agents"]["enabled"])
        self.assertEqual(config["agents"]["max_concurrent_threads_per_session"], 8)
        self.assertEqual(config["agents"]["default_subagent_model"], "gpt-6.2-sol")
        self.assertEqual(config["agents"]["default_subagent_reasoning_effort"], "medium")
        development = (ROOT / "docs/development.md").read_text(encoding="utf-8")
        self.assertIn(
            "Keep any explicit primary-session override aligned with Sol/xhigh.", development
        )
        self.assertNotIn("Astra/xhigh", development)

    def test_explicit_roles_and_permissions(self) -> None:
        for role, model, effort, sandbox in (
            ("implementation-worker", "gpt-6.2-sol", "high", "workspace-write"),
            ("specification-researcher", "gpt-6.2-sol", "high", "read-only"),
            ("reviewer", "gpt-6.2-sol", "high", "read-only"),
            ("presentation-worker", "gpt-6.1-terra", "medium", "workspace-write"),
            ("verifier", "gpt-6-luna", "high", "workspace-write"),
        ):
            with self.subTest(role=role):
                config = tomllib.loads(
                    (ROOT / f".codex/agents/{role}.toml").read_text(encoding="utf-8")
                )
                self.assertEqual(config["name"], role.replace("-", "_"))
                self.assertEqual(config["model"], model)
                self.assertEqual(config["model_reasoning_effort"], effort)
                self.assertEqual(config["sandbox_mode"], sandbox)
                instructions = config["developer_instructions"]
                self.assertIn("AGENTS.md", instructions)
                self.assertIn("GitHub writes", instructions)
                if role == "presentation-worker":
                    for required in (
                        "explicit file ownership",
                        "Escalate architecture, native-format semantics, security, migrations",
                        "Browser and application inspection is read-only",
                        "A Sol reviewer independently checks the original requirements",
                    ):
                        self.assertIn(required, instructions)
                if role == "reviewer":
                    self.assertIn("original user requirements", instructions)
                    self.assertIn("independent expected results", instructions)
                if role == "verifier":
                    flattened = " ".join(instructions.split())
                    self.assertIn(
                        "./scripts/check-all.sh --check only when full local verification is "
                        "specifically assigned",
                        flattened,
                    )
                    self.assertIn("Never run the default formatting gate", flattened)
                    self.assertIn("Escalate complex failure diagnosis to a Sol agent", instructions)
                if role in {"implementation-worker", "presentation-worker", "verifier"}:
                    self.assertIn(
                        "applicable changed-file formatting, lint, and whitespace checks",
                        " ".join(instructions.split()),
                    )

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
            "The primary manager always uses `gpt-6-sol` with `xhigh` reasoning",
            "default subagents use `gpt-6.2-sol` with `medium` reasoning",
            "Task-specific subagents may use `gpt-6.2-sol`, `gpt-6.1-terra`, `gpt-6-luna`, or "
            "`gpt-6.2-astra` with `medium`, `high`, or `xhigh` reasoning",
            "Reserve `gpt-6.2-astra` for very hard tasks",
            "up to eight concurrent subagents plus the primary manager (nine agents in total)",
            "subject to the session's actual runtime limit",
            "Eight is a ceiling, not a target or eight distinct roles",
            "several subagents may use the same role for independent tasks",
            "The `agents.max_concurrent_threads_per_session` setting counts concurrent "
            "subagents and excludes the primary manager",
            "Do not create nested agents to evade the limit",
            "Never run two writers in one checkout",
            "at most one complete gate or heavy runtime suite at a time across this workspace",
            "Do not work on or modify any repository outside this explicit allowlist",
            "For assigned work within this scope",
            "routine implementation and recovery, task branches and worktrees, safe cleanup, "
            "the issue and PR lifecycle, ordinary release preparation",
            "excludes unrelated backlog work, discussion-only proposals, and product scope "
            "expansion",
            "A later user instruction may narrow or revoke this permission",
            "Full local CI and test suites are optional, and documentation work requires no Rust "
            "or container tooling",
            "GitHub Required CI and independent review remain merge gates",
            "ready, mergeable, independently reviewed, and has every required check successful",
            "normal protected merge method with an exact-head safeguard",
            "Never bypass branch protection or use an administrator override",
            "the Architect designates one Integration writer for that task",
            "Prefer the checked-in `integration_worker` role",
            "only the Architect may designate a substitute using `gpt-6.2-sol` with `high` "
            "reasoning, existing rights, and the same task scope and safeguards",
            "Before the substitute writes, the Architect records the reason for the "
            "substitution and the exact handoff, including the substitute, task, repository, "
            "permitted target worktree, and authorized Git and GitHub writes",
            "Only the designated Integration writer performs the task's Git and GitHub writes, "
            "working from its permitted target worktree",
            "An eligible Website or documentation merge may trigger the existing automatic "
            "publication",
            "Complete main CI, exact-revision and stale-candidate safeguards, existing "
            "permissions, and any configured production environment approval still apply",
            "manual production deployment and other manual production operations, deliberate "
            "releases or release-image builds and publication, new deployment behavior, protection "
            "changes, other administrative or security changes, major out-of-scope decisions, and "
            "actions that risk irreversible loss",
            "Escalate those decisions only through the Architect, who obtains explicit owner "
            "approval",
            "Escalate missing owner-only access only through the Architect for the owner to "
            "resolve",
            "Fast-forward local `main` only where the task permits the write and the checkout "
            "is clean",
        ):
            self.assertIn(required, flattened)
        for obsolete in (
            "Use at most three subagents",
            "up to nine concurrent subagents",
            "Nine is a ceiling",
            "does not authorize a merge",
            "Merge only when the user explicitly authorizes",
            "The primary agent owns Git and GitHub writes",
            "synchronize the primary checkout",
            "Run `./scripts/check-all.sh`; a failure is a hard gate",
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
