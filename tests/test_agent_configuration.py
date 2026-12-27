"""Repository-local agent roles and complete check-only gate contracts."""

import subprocess
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class AgentConfigurationTests(unittest.TestCase):
    def test_primary_and_bounded_defaults(self) -> None:
        config = tomllib.loads((ROOT / ".codex/config.toml").read_text(encoding="utf-8"))
        self.assertEqual(config["model"], "gpt-6.2-sol")
        self.assertEqual(config["model_reasoning_effort"], "medium")
        self.assertTrue(config["agents"]["enabled"])
        self.assertEqual(config["agents"]["max_concurrent_threads_per_session"], 4)
        self.assertEqual(config["agents"]["default_subagent_model"], "gpt-6.2-sol")
        self.assertEqual(config["agents"]["default_subagent_reasoning_effort"], "medium")
        development = (ROOT / "docs/development.md").read_text(encoding="utf-8")
        self.assertIn("[shared agent guide](development/orca-agents.md)", development)
        self.assertIn("[`.codex/config.toml`](../.codex/config.toml)", development)
        self.assertIn(
            "verify the actual admitted role, model, and effort", " ".join(development.split())
        )
        self.assertNotIn("Sol/xhigh", development)

    def test_explicit_roles_and_permissions(self) -> None:
        roles = (
            (
                "implementation-worker.toml",
                "implementation_worker",
                "gpt-6.2-sol",
                "high",
                "workspace-write",
            ),
            (
                "integration-worker.toml",
                "integration_worker",
                "gpt-6.2-sol",
                "high",
                "workspace-write",
            ),
            (
                "presentation-worker.toml",
                "presentation_worker",
                "gpt-6.1-terra",
                "medium",
                "workspace-write",
            ),
            ("reviewer.toml", "reviewer", "gpt-6.2-sol", "high", "read-only"),
            (
                "specification-researcher.toml",
                "specification_researcher",
                "gpt-6.2-sol",
                "high",
                "read-only",
            ),
            ("verifier.toml", "verifier", "gpt-6-luna", "medium", "workspace-write"),
        )
        profiles = ROOT / ".codex/agents"
        guidance = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertCountEqual(
            [path.name for path in profiles.glob("*.toml")],
            [filename for filename, *_ in roles],
        )
        for filename, name, model, effort, sandbox in roles:
            with self.subTest(role=name):
                config = tomllib.loads((profiles / filename).read_text(encoding="utf-8"))
                self.assertEqual(config["name"], name)
                self.assertEqual(config["model"], model)
                self.assertEqual(config["model_reasoning_effort"], effort)
                self.assertEqual(config["sandbox_mode"], sandbox)
                self.assertIn(f"[`{name}`](.codex/agents/{filename})", guidance)
                instructions = " ".join(config["developer_instructions"].split())
                self.assertIn("AGENTS.md", instructions)
                self.assertIn("GitHub writes", instructions)
                self.assertIn("Delegate only with architect approval", instructions)
                if name == "implementation_worker":
                    self.assertIn("Run assigned focused checks", instructions)
                    self.assertIn("request fresh checks after edits", instructions)
                if name == "integration_worker":
                    for required in (
                        "sole integration writer for the task",
                        "Merge only on explicit architect direction",
                        "normal protected merge process with an exact-head safeguard",
                        "explicit owner approval through the architect",
                        "verify applicable formatting, lint, and whitespace checks on "
                        "the changed files",
                    ):
                        self.assertIn(required, instructions)
                if name == "presentation_worker":
                    for required in (
                        "explicit file ownership",
                        "Escalate architecture, specification semantics, security, migrations",
                        "Browser and application inspection is read-only",
                        "A Sol reviewer independently checks the original requirements",
                        "Run focused assigned checks",
                    ):
                        self.assertIn(required, instructions)
                if name == "reviewer":
                    self.assertIn("original user requirements", instructions)
                    self.assertIn("independent expected results", instructions)
                    self.assertIn("source ownership, generated routes, privacy", instructions)
                if name == "specification_researcher":
                    self.assertIn("Do not edit repository files", instructions)
                    self.assertIn("Use primary and official sources", instructions)
                if name == "verifier":
                    self.assertIn(
                        "check applicable formatting, lint, and whitespace on the changed files",
                        instructions,
                    )
                    self.assertIn(
                        "Run local tests or full local CI only when assigned", instructions
                    )
                    self.assertIn("Run formatting and linting in explicit check mode", instructions)
                    self.assertIn("Escalate complex failure diagnosis to a Sol agent", instructions)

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
                "- `Strukturpiloten/kubernetes-lens`",
                "- `Strukturpiloten/containers`",
            ],
        )
        flattened = " ".join(instructions.split())
        for required in (
            "[shared agent guide](docs/development/orca-agents.md)",
            "[`.codex/config.toml`](.codex/config.toml)",
            "verify the actual admitted role, model, effort, and checkout before substantive work",
            "Default to one worker",
            "Limit the team to four active workers across all eight projects, "
            "including nested and reserved workers and excluding the Architect",
            "Honor tighter runtime limits",
            "The `agents.max_concurrent_threads_per_session` setting counts worker threads, "
            "excluding the primary session",
            "Workers need Architect approval to delegate bounded work within their scope and "
            "permissions",
            "Subagents cannot delegate",
            "Never run two writers in one checkout",
            "at most one complete gate or heavy runtime suite at a time across this workspace",
            "Do not work on or modify any repository outside this explicit allowlist",
            "For assigned work within this scope",
            "routine implementation and recovery, task branches and worktrees, safe cleanup, "
            "the issue and PR lifecycle, ordinary release preparation",
            "excludes unrelated backlog work, discussion-only proposals, and product scope "
            "expansion",
            "A later user instruction may narrow or revoke this permission",
            "local preflight is limited to applicable formatting, lint, and whitespace checks on "
            "changed files",
            "Full local CI and test suites are optional, and documentation work requires no Rust "
            "or container tooling",
            "GitHub Required CI and independent review remain merge gates",
            "ready, mergeable, independently reviewed, and has every required check successful",
            "The Integration writer merges only after the Architect reviews the actual diff "
            "and evidence and directs the merge",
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
            "for release and deployment pull requests and changes to deployment paths",
            "Escalate those decisions only through the Architect, who obtains explicit owner "
            "approval",
            "Escalate missing owner-only access only through the Architect for the owner to "
            "resolve",
            "Fast-forward local `main` only where the task permits the write and the checkout "
            "is clean",
            "Use `./scripts/check-all.sh --check` only when full local verification is "
            "specifically assigned",
        ):
            self.assertIn(required, flattened)
        for obsolete in (
            "`gpt-6-sol`",
            "`gpt-6.2-astra`",
            "up to eight concurrent subagents",
            "up to nine concurrent subagents",
            "does not authorize a merge",
            "Merge only when the user explicitly authorizes",
            "The primary agent owns Git and GitHub writes",
            "synchronize the primary checkout",
            "Run `./scripts/check-all.sh`; a failure is a hard gate",
        ):
            self.assertNotIn(obsolete, flattened)

    def test_shared_guide_preserves_admission_and_escalation_boundaries(self) -> None:
        guide = " ".join(
            (ROOT / "docs/development/orca-agents.md").read_text(encoding="utf-8").split()
        )
        for required in (
            "Only the architect defaults to `gpt-6.3-astra` with `xhigh` reasoning",
            "after a documented technical Sol failure on the same problem and explicit architect "
            "approval, followed by Sol review",
            "Environment, network, and CI failures do not qualify",
            "Do not use model aliases, implicit defaults, or implicit fallback for model or effort",
            "Verify the actual admitted model and effort of the active chat against the requested "
            "and effective settings",
            "compare the loaded developer instructions with the pinned profile",
            "Containers and Website keep their distinct workflows",
        ):
            self.assertIn(required, guide)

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
