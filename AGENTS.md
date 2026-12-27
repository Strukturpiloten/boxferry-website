# Repository guidance for coding agents

This file applies to the entire BoxFerry website repository.

## Read before changing the site

Read these documents in order:

1. `README.md`
2. `docs/architecture.md`
3. `docs/development.md`
4. `docs/dependency-policy.md`
5. `docs/decisions/README.md` and all accepted decisions

If a change contradicts an accepted decision, update or supersede it in the same change.

## Repository boundaries

- This repository owns the BoxFerry product homepage, shared documentation navigation, search,
  visual identity, documentation assembly, site validation, and deployment.
- BoxFerry user, CLI, conversion, diagnostic, privacy, architecture, and contributor documentation
  belongs in the `boxferry` repository.
- Format-specific library documentation belongs in the corresponding ComposeLens, PodmanLens, or
  QuadletLens repository.
- Do not duplicate technical Markdown from another repository. Add an explicit source mapping to
  `documentation-sources.toml` after the source document has been rewritten and accepted.
- Generated content under `.generated/` and static output under `site/` must never be committed.
- Do not add analytics, tracking, remote fonts, or third-party browser scripts without an accepted
  privacy and dependency decision.

## Non-negotiable behavior

- Keep `https://boxferry.dev/` canonical and the unified documentation below `/docs/`.
- A production build uses only exact repository revisions from `documentation-sources.toml`.
- Reject absolute, parent-traversing, duplicate, or symlinked source mappings.
- Never include secrets, raw environments, private runtime data, or host paths in site artifacts,
  fixtures, diagnostics, or snapshots.
- Keep all literal color values in `content/assets/stylesheets/tokens.css`.
- Default to dark mode while retaining a user-selectable light mode.
- Treat Zensical warnings as build failures.
- Start every repository-owned complete YAML document with `---`.
- Pin external GitHub Actions to full commit SHAs with exact release-tag comments. Internal shared
  automation follows the reviewed full-SHA bootstrap exception in
  [ADR 0005](docs/decisions/0005-shared-validation-and-dependency-admission.md).

## Canonical development commands

```shell
./scripts/check-all.sh
./scripts/serve.sh
./scripts/build-site.sh
```

For ordinary pull requests, local preflight is limited to applicable formatting, lint, and
whitespace checks on changed files. Recheck files edited after validation. Full local CI and test
suites are optional, and documentation work requires no Rust or container tooling. Follow any
explicit task-specific validation requirements. GitHub Required CI and independent review remain
merge gates.

For optional full local verification, `./scripts/check-all.sh` formats owned files before
validating them. `./scripts/check-all.sh --check` runs the same checks without formatting.

## Testing requirements

- Add positive and negative unit tests for documentation-assembly behavior.
- Test path traversal, symlinks, duplicate destinations, invalid manifests, and revision handling.
- Keep documented commands executable and validate generated public routes.
- Validate source Markdown and the generated static site without external-network dependency.

## GitHub issue-to-PR workflow

When a task includes an issue-to-PR lifecycle, the designated Integration writer follows this
workflow in the permitted target worktree.

1. Inspect the status and complete diff; preserve unrelated changes.
2. Search for a duplicate issue and create a focused issue when none exists.
3. Fetch and verify the current `origin/main`, then create `TheRealBecks/issue<NUMBER>` from it in
   the permitted target worktree. Preserve existing task branches and use a different base only
   when the task assigns one.
4. Run the applicable changed-file formatting, lint, and whitespace checks and fix any failures
   before committing, pushing, or opening the PR.
5. Stage only explicit in-scope paths, run `git diff --cached --check`, and review the staged diff.
6. Use a non-release Conventional Commit type for documentation, tests, CI, build tooling, and
   repository maintenance.
7. Push the issue branch and open a ready-for-review PR containing `Closes #<NUMBER>`.
8. Read back and report the issue, branch, commit, validation, PR URL, and check state.

## Workspace scope and standing GitHub authorization

The owner grants standing authorization for assigned work only in these workspace repositories:

- `Strukturpiloten/boxferry`
- `Strukturpiloten/compose-lens`
- `Strukturpiloten/podman-lens`
- `Strukturpiloten/quadlet-lens`
- `Strukturpiloten/boxferry-website`
- `Strukturpiloten/docker-lens`

Do not work on or modify any repository outside this explicit allowlist, including its issues,
pull requests, branches, settings, or workflows. An upstream documentation reference is not
permission to operate on that upstream repository. A newly discovered checkout is not implicitly
in scope.

For assigned work within this scope, standing authorization covers routine implementation and
recovery, task branches and worktrees, safe cleanup, the issue and PR lifecycle, ordinary release
preparation such as drafting notes, and eligible protected merges. The designated Integration
writer may perform the Git and GitHub writes for those operations without renewed approval.
Keep the assigned repositories, worktrees, files, and deliverables within their exact task
boundaries. This grant excludes unrelated backlog work, discussion-only proposals, and product
scope expansion. A later user instruction may narrow or revoke this permission.

Immediately before merging or entering a required merge queue, read back the exact head commit and
verify that the pull request is ready, mergeable, independently reviewed, and has every required
check successful. Use the normal protected merge method with an exact-head safeguard. Reverify
any changed head before proceeding. Never bypass branch protection or use an administrator
override. Afterward, follow the [post-merge steps](#after-an-authorized-merge).

An eligible Website or documentation merge may trigger the existing automatic publication in
[ADR 0006](docs/decisions/0006-validated-main-publication.md) without a separate approval to merge.
Complete main CI, exact-revision and stale-candidate safeguards, existing permissions, and any
configured production environment approval still apply.

The owner reserves manual production deployment and other manual production operations, deliberate
releases or release-image builds and publication, new deployment behavior, protection changes,
other administrative or security changes, major out-of-scope decisions, and actions that risk
irreversible loss.
Escalate those decisions only through the Architect, who obtains explicit owner approval before
work proceeds. Escalate missing owner-only access only through the Architect for the owner to
resolve. Routine in-scope decisions and recoverable failures use the standing grant.

When a task needs Git or GitHub writes, the Architect designates one Integration writer for that
task. Prefer the checked-in `integration_worker` role. If it is missing or unusable, only the
Architect may designate a substitute using `gpt-6.2-sol` with `high` reasoning, existing rights,
and the same task scope and safeguards. Before the substitute writes, the Architect records the
reason for the substitution and the exact handoff, including the substitute, task, repository,
permitted target worktree, and authorized Git and GitHub writes. Only the designated Integration
writer performs the task's Git and GitHub writes, working from its permitted target worktree.
Implementation, presentation, research, review, and verification roles do not acquire Integration
authority by assignment alone.

## Agent roles and verification

Use [`presentation_worker`](.codex/agents/presentation-worker.toml) with `gpt-6.1-terra` and
`medium` reasoning for bounded documentation, website presentation, visual inspection, and small
presentation fixes with explicit expected behavior. Escalate architecture, native-format semantics,
security, migrations, and ambiguous changes to a Sol agent. A Sol reviewer independently checks the
result, and Required CI gates protected merges. Task-specific Terra effort may be
`medium`, `high`, or `xhigh`. This role grants no additional permissions or browser/API mutation,
publication, or deployment authority. The allocation follows [OpenAI model guidance](https://learn.chatgpt.com/docs/model-selection)
and [Terra capabilities](https://developers.openai.com/api/docs/models/gpt-6.1-terra); compare
representative results rather than assuming superiority.
Start a new trusted project session to load changed role definitions; editing TOML does not switch
already running agents.

Model defaults belong in [`.codex/config.toml`](.codex/config.toml); task-specific models and
reasoning belong in [`.codex/agents/`](.codex/agents/). The primary manager always uses
`gpt-6-sol` with `xhigh` reasoning. Implementation, specification research, and independent review
use `gpt-6.2-sol` with `high` reasoning; default subagents use `gpt-6.2-sol` with `medium`
reasoning. Check-only verification uses `gpt-6-luna` with `high` reasoning.
Use Luna for bounded read-only exploration and Sol for difficult failure diagnosis.
Task-specific subagents may use `gpt-6.2-sol`, `gpt-6.1-terra`, `gpt-6-luna`, or `gpt-6.2-astra`
with `medium`, `high`, or `xhigh` reasoning. Reserve `gpt-6.2-astra` for very hard tasks.
These model settings do not expand the workspace scope or grant additional permissions.

- Delegate bounded tasks when independent work can usefully proceed in parallel. Define the shared
  contract and explicit repository, checkout, and file ownership before delegation.
- Use up to eight concurrent subagents plus the primary manager (nine agents in total), subject to
  the session's actual runtime limit. Eight is a ceiling, not a target or eight distinct roles:
  several subagents may use the same role for independent tasks. Do not create nested agents to
  evade the limit. The `agents.max_concurrent_threads_per_session` setting counts concurrent
  subagents and excludes the primary manager.
- Never run two writers in one checkout. Use separate assigned repositories or worktrees for
  concurrent implementation. Research and review remain read-only.
- The reviewer checks the original requirements and independent expected results, not just agreement
  between the implementation and its tests.
- After writing finishes, a verifier assigned to the task runs the applicable scoped checks and
  reports failures without formatting or editing tracked files. Use
  `./scripts/check-all.sh --check` only when full local verification is specifically assigned.
  Ignored build artifacts and caches are allowed.
- Run at most one complete gate or heavy runtime suite at a time across this workspace. Agent
  concurrency is not permission for competing builds. The Integration writer reviews the final
  diff and verifies the assigned checks and independent review before integration.

## Cross-repository workflow version policy

The shared mechanics and rollout contract live in BoxFerry's
[automation guide](https://github.com/Strukturpiloten/boxferry/blob/main/docs/automation.md) and
[dependency policy](https://github.com/Strukturpiloten/boxferry/blob/main/docs/dependency-policy.md).
Bind the manifest, shared workflows and common Renovate preset to one reviewed immutable revision.
Keep website source locks, strict builds, privacy, budgets, cleanup and protected deployment here.
One repository passing does not establish rollout completion.

Every changed software pin needs real integrity evidence and one Renovate owner. Keep external
Actions at full SHAs with exact release-tag comments; the infrastructure-only bootstrap exception
is recorded in ADR 0005. Review affected consumers, grouping, approvals and regression evidence
in the same change. Preserve historical evidence and intentional fixtures. Never weaken an
integrity or compatibility gate to make automatic updates pass.

The standing authorization and owner reservations above apply to shared workflow updates. Agent
models remain maintainer-owned routing policy, not automatically updated software dependencies.

## Code discovery

For code discovery, use an available codebase-memory graph first; otherwise use CodeGraph only if
the repository already has a usable index. Do not create an index without user authorization.
If neither graph is available or a query cannot answer the question, use `rg` and targeted reads.
For string literals, configuration, scripts, and documentation, start with `rg` directly.

## After an authorized merge

The Integration writer reads back the merged state and exact merge commit and fetches `origin/main`
from the permitted target worktree. Fast-forward local `main` only where the task permits the
write and the checkout is clean. Leave unrelated worktrees and divergent branches alone. Remove
only a clean recorded task worktree with `git worktree remove <recorded-path>`. Delete its local
issue branch only after verifying that its tip is the merged PR head and holds no other work. A
squash merge may require `git branch --delete --force TheRealBecks/issue<NUMBER>` after that
verification. Inspect `git worktree prune --dry-run --verbose` before pruning, and prune only when
it would remove task-owned entries. Read back `git worktree list --porcelain` and
`git status --short --branch`.
