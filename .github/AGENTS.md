# GitHub automation guidance

The [root guidance](../AGENTS.md) applies. Follow the [shared automation guide](https://github.com/Strukturpiloten/boxferry/blob/main/docs/automation.md)
and [website development guide](../docs/development.md) for trusted-base bindings, local checks,
and Required CI. Keep the manifest, workflows, and preset on one reviewed immutable revision.
Preserve exact documentation-source locks, existing permissions, and the
[deployment runbook](../docs/deployment.md)'s historical toolchain exception, artifact retention,
and rollback.

Eligible Website and documentation merges may trigger routine publication under
[ADR 0006](../docs/decisions/0006-validated-main-publication.md). Preserve complete main CI,
exact-revision and stale-candidate guards, and any configured production environment approval.
Route manual production operations, including deploy, bootstrap, rollback, and key operations,
and changes to deployment behavior through the Architect for explicit owner approval.
