# Working on Serpzilla Agent Skills

- Use English for public materials and commit messages.
- Keep the product plugin and platform skill named `serpzilla`. Name task skills after the job they support, such as `serpzilla-seo`.
- Edit the shared agent rules in `llms.txt` and run `python3 scripts/sync_rules.py` to update both skills.
- Keep reference files linked from the corresponding `SKILL.md`. Use synthetic domains and data in examples and evals.
- Never call `purchase_placement`, `purchase_rent_placement`, `purchase_context_placement` or `perform_placement_action` to verify a change. The tools act on real placements and account funds.
- Run the checks listed in [README.md](README.md#development-checks) before review. Keep the skill and plugin versions aligned with [VERSIONS.md](VERSIONS.md).

## Git process

Branch names:

- `feat/<what>` — a new skill capability;
- `fix/<what>` — a fix;
- `docs/<what>` — documentation;
- `chore/<what>` — infrastructure, workflows, scripts.

Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/) in English:
`feat: add favorites lists`, `fix: correct placement statuses`, `docs: add AGENTS.md`,
`chore: bump actions to v6`.

Checklist before a PR:

- [ ] The version is bumped identically in each skill, the plugin manifests, the marketplace and
      `VERSIONS.md` (if `skills/**` or `packaging/**` changed)
- [ ] `VERSIONS.md` has a `### X.Y.Z (date)` section whose first line works as a title
- [ ] The short description for claude.ai is updated if `description` changed
- [ ] JSON in `.claude-plugin/` is valid
- [ ] Every file in `references/` is linked from `SKILL.md`
- [ ] No secrets, tokens or real account identifiers
- [ ] `python3 scripts/check_versions.py --base origin/main` passes

## Checking for updates

`VERSIONS.md` is the public version checkpoint: agents can compare the version listed there with
their local copy of the skill. If you add update instructions to the skill or README, use this
file rather than `plugin.json`:

```bash
curl -fsSL https://raw.githubusercontent.com/SerpzillaOfficial/agent-skills/main/VERSIONS.md
```

Updates are performed by the user: `git pull` (if the repository is cloned) or re-installing the
archive/plugin. Do not promise auto-updates — third-party marketplaces do not have them.

## Claude Code only

Claude Code supports dynamic command substitution via `` !`command` `` in `SKILL.md`. **Do not
use this syntax in the skill**: other agents will see the literal string instead of the result
and the instruction becomes garbage. If such substitution is needed, use it only in local
project overrides, never in files of this repository.

`CLAUDE.md` at the root is a thin wrapper: an `@AGENTS.md` import and three notes about Claude
Code. It holds no rules of its own, so the instructions cannot contradict `AGENTS.md`.
