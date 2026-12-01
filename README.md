# Serpzilla Agent Skills

Use Serpzilla to find and qualify publisher sites, estimate placement costs, and purchase guest posts, link insertions or rentals after approving the order.

| Skill | What it does |
|---|---|
| [`serpzilla`](skills/serpzilla/SKILL.md) | Connect to Serpzilla MCP, manage projects and anchors, search by format, buy placements and manage their status |
| [`serpzilla-seo`](skills/serpzilla-seo/SKILL.md) | Check which domains on a prospect list sell placements, find similar sites, qualify offers and verify published links |

The skills can use a plan or a prospect list from [Marketing Skills](https://github.com/coreyhaines31/marketingskills) if you already have one.

## Install

Choose your assistant below. The plugin includes both skills and the MCP connection.

### Option 1. Claude

For the plugin installation, open **Customize → Plugins**, add `https://github.com/SerpzillaOfficial/agent-skills` as a marketplace and install **serpzilla**. Open the plugin’s **Connectors** tab, add the Serpzilla connector and choose **Connect**. For a manual installation with ZIPs, follow these steps.

1. Add `https://mcp.serpzilla.com/mcp` as a custom connector and choose **Connect**. Follow the [Serpzilla setup guide](https://serpzilla.com/api/mcp/) for the sign-in screens.
2. Download `serpzilla-claude-web.zip` and `serpzilla-seo-claude-web.zip` from the release. Upload each ZIP through **Customize → Skills**.

### Option 2. Claude Code

```text
/plugin marketplace add SerpzillaOfficial/agent-skills
/plugin install serpzilla@serpzilla
```

The plugin includes both skills and configures the remote MCP endpoint. Sign in when prompted. If you install the skills separately, add the connector yourself.

```bash
claude mcp add --transport http serpzilla https://mcp.serpzilla.com/mcp
```

### Option 3. Codex

```bash
codex plugin marketplace add SerpzillaOfficial/agent-skills
codex plugin add serpzilla@serpzilla
```

Alternatively, add the marketplace in the plugin browser and install Serpzilla. If you install only the skills, configure the MCP server separately.

```bash
codex mcp add serpzilla --url https://mcp.serpzilla.com/mcp
```

### Option 4. ChatGPT

Add the MCP URL as a custom app if your workspace supports it. If your workspace supports skill uploads, use `serpzilla.zip` and `serpzilla-seo.zip` from the release.

### Option 5. Cursor, Windsurf and other Agent Skills clients

```bash
npx skills add SerpzillaOfficial/agent-skills
```

Add `https://mcp.serpzilla.com/mcp` as a custom MCP server in the client. For manual installation, download `serpzilla.zip` and `serpzilla-seo.zip` and extract the skill folders to the client's skills directory.

## Sign in to MCP

Register as an advertiser at [Serpzilla](https://serpzilla.com) if you need an account. Enter your account email and [API token](https://passport.serpzilla.com/security/token/) on the Serpzilla sign-in page. Search and comparison work with a zero balance. Purchases spend the account's balance and require your approval of the exact set and total.

## Update

[VERSIONS.md](VERSIONS.md) lists the packaged versions. For a plugin install, refresh the Claude Code marketplace with `/plugin marketplace update serpzilla` and update the plugin with `/plugin update serpzilla@serpzilla`. In Codex, run `codex plugin marketplace upgrade serpzilla` and install the current version through the plugin browser or `codex plugin add serpzilla@serpzilla`. For a CLI or ZIP install, rerun the install command or replace the existing skill folders with the current archives.

## Development checks

`llms.txt` contains the shared rules. Edit those rules there, then run `python3 scripts/sync_rules.py` to update both skills. Run the following checks before review.

```bash
python3 scripts/sync_rules.py --check
python3 scripts/validate_skills.py
python3 scripts/package_skill.py --check
python3 scripts/package_skill.py
```

The build writes regular and Claude web archives for both skills to `dist/`. Each variant has a versioned filename and a stable filename. On a skill or packaging change, update `metadata.version` in each skill, the plugin versions and [VERSIONS.md](VERSIONS.md). The coverage reference identifies the date of its catalogue snapshot. Use a fresh agent context with synthetic data when running the scenario fixtures in `evals/`.

## License

The plugin manifests declare MIT.
