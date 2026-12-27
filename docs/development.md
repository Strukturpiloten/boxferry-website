# Development

## Supported environment

The preferred environment is the BoxFerry five-repository Dev Container workspace. It provides the
same pinned file-quality tools used by BoxFerry, ComposeLens, PodmanLens, and QuadletLens, plus
`uv` for the Zensical and Python toolchain.

The sibling checkouts must share one parent directory:

```text
boxferry/
boxferry-website/
compose-lens/
podman-lens/
quadlet-lens/
```

## Local checks and required CI

For an ordinary pull request, run applicable formatting, lint, and whitespace checks on changed
files. Use the [individual-file commands](#shared-formatters) below and `git diff --check`. Full
local CI and test suites are optional. Documentation preflight needs neither Rust nor the Dev
Container. Follow any explicit task-specific validation requirements.

For optional change-aware feedback, run `./scripts/check-changes.sh` or the matching VS Code task. It
uses the immutable shared launcher and `scripts/validation-policy.json`. Known maintenance prose
gets formatting, spelling and offline links. Website-owned public Markdown gets those checks,
safe documentation assembly, a clean strict Zensical build and authored Markdown-route checks.
The public-prose task does not build Rust API artifacts. Mixed source/configuration changes and
unknown or unsafe comparisons run the complete gate. Pass another trusted base ref as the first
argument for a stacked branch.

Pull requests and merge queues use policy from their exact trusted base. The stable `Required CI`
check independently verifies the plan and selected job outcomes. Protected merges require
independent review and successful Required CI. Main pushes and manually dispatched CI always run
the complete locked-source check.

`.github/automation.json`, shared workflow references and the common Renovate preset select one
immutable BoxFerry automation revision. Adoption first installs the complete-only manifest, policy
and trusted service. A subsequent change enables shared planning and admission. Rollback restores
the previous reviewed revision in all three locations. The production workflow still validates
the exact selected revision before entering its protected environment.

For optional full local verification, run:

```console
./scripts/check-all.sh
```

The task formats owned files, checks spelling, validates every supported file type, runs Python
tests and Node consent-lifecycle tests, regenerates token-derived brand assets, assembles the documentation, performs a strict
Zensical build, generates first-party Lens Rustdoc and authored Markdown alternatives, checks
required public routes and assets, and
prepares the Apache deployment artifact, validates its privacy and server-policy boundaries, and
checks local links without contacting external web servers.

Brand direction, asset inventory, accessibility targets, and regeneration details are documented
in [`brand.md`](brand.md).

## Preview

Start a local preview after assembling content from the sibling repositories:

```console
./scripts/serve.sh
```

Open `http://localhost:8000/`. The preview is a complete static build, including the generated Lens
Rust API pages.

The shared preview task has a two-hour watchdog; restart it when needed.

The temporary documentation plan under `temp/` is deliberately excluded from Git and from the
public build.

## Author documentation

Read [`content-guidelines.md`](content-guidelines.md) before adding a public page. Technical text
and executable examples stay in the repository that owns the behavior. The website owns assembly,
shared navigation, presentation, and generated rule pages.

Use [`customization.md`](customization.md) for the exact navigation, content-width, color-token, and
logo entry points.

After changing a displayed BoxFerry command, update its entry in
`boxferry/docs/documentation-examples.toml` through the owning repository's review and CI before
updating the website revision pin.

## Clean checkout

With Node.js 22 or newer, Git and Python installed, the verified launcher supplies canonical
uv, Ruff and ty. For the complete build:

```console
./scripts/check-all.sh --check
```

Locked assembly may access GitHub to obtain exact revisions declared in
`documentation-sources.toml`. Normal local validation uses sibling checkouts and does not download
documentation sources. Rustdoc reuses the same local or revision-verified source selected for the
Markdown build.

## Agent-assisted verification

Use the [shared agent guide](development/orca-agents.md) for model selection and launch
verification. Repository defaults live in [`.codex/config.toml`](../.codex/config.toml), and the
website's role assignments and permission boundaries are in [`AGENTS.md`](../AGENTS.md).
Reload a trusted project session after updating configuration and verify the actual admitted
role, model, and effort before starting work.

Verifiers run assigned checks without editing tracked files. For specifically assigned full local
verification, `./scripts/check-all.sh --check` runs the complete gate without formatting. The
default command (or `--fix`) formats first. Both modes run the same checks and may update ignored
caches and build artifacts. The designated Integration writer handles authorized Git and GitHub
writes from the permitted target worktree under [`AGENTS.md`](../AGENTS.md).

## Shared formatters

Prettier and markdownlint-cli2 use the same immutable automation revision as the other
shared tasks. The website owns its configuration, ignores, file inventories and expected
results. cspell remains in the website npm manifest and native lockfile. Ordinary CI uses
the full, maintenance, or public-prose scripts selected by the trusted base. Those scripts are
also available for optional local feedback.

For an individual file, run from the website checkout:

```console
python3 scripts/shared-ci.py node-tool --cwd "$PWD" prettier --config "$PWD/.prettierrc.json" --ignore-path "$PWD/.prettierignore" --check README.md
python3 scripts/shared-ci.py node-tool --cwd "$PWD" markdownlint-cli2 --config "$PWD/.markdownlint.json" :README.md
```

Use Prettier's `--write` or markdownlint-cli2's `--fix` to apply corrections. The shared
launcher installs locked tools without relying on formatter executables on PATH. There is
no website-owned container image; the BoxFerry workspace image is maintained by its producer.
The initial migration needs the admitted producer revision before these commands can run;
routine upgrades use the existing grouped automation update.

Production deployment also invokes the complete validation script. Its historical rebuild
path installs the selected source's native npm lock; admission must account for that coupling.
Changes to deployment behavior require explicit owner approval through the Architect.
