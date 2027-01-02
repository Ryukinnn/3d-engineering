# Platform support and remote installation — v1.5.1

3D Engineering maintains four portable Agent Skills as the single source of truth:

- `ryu-animation`
- `ryu-games-3d`
- `ryu-design-blender`
- `ryu-clone`

Target hosts remain Codex, Claude Code, Antigravity, and OpenCode. The repository stores source skills under `.agents/skills/`. This path is intentionally hidden and the GitHub CLI install command must include `--allow-hidden-dirs`.

## Recommended: install straight from GitHub

Users do not need to clone this repository, download its ZIP, or identify a local folder. Use GitHub CLI v2.91.0+ and install the repository's four skills directly:

```bash
gh skill install Ryukinnn/3d-engineering --all --allow-hidden-dirs --agent codex --scope user
```

Use the corresponding agent ID:

| Host | `--agent` value | Project skill source / discovery | User skill source / discovery |
|---|---|---|---|
| Codex | `codex` | `.agents/skills/` | `~/.agents/skills/` |
| Claude Code | `claude-code` | `.claude/skills/` | `~/.claude/skills/` |
| Antigravity | `antigravity` | `.agents/skills/` | `~/.gemini/config/skills/` |
| OpenCode | `opencode` | `.opencode/skills/` (also accepts `.agents/skills/`) | `~/.config/opencode/skills/` (also accepts `~/.agents/skills/`) |

Use `--scope project` for the current workspace or `--scope user` for the user's global skill directory. `--all` installs every discovered skill. `--allow-hidden-dirs` is required for this repository's `.agents/skills/` source. The CLI's `--agent` values and destination paths are defined by GitHub CLI and may evolve because `gh skill` is currently public preview. See [the GitHub CLI install manual](https://cli.github.com/manual/gh_skill_install).

### Updates and existing installations

- Skills installed with GitHub CLI metadata can be checked with `gh skill update --dry-run`; update only the selected skills or use `gh skill update --all` when a full update is intended.
- Existing skills installed by a different installer may not carry GitHub source metadata. To replace those skill folders from this repository, review local changes first and use `gh skill install ... --all --allow-hidden-dirs --agent <id> --scope <project|user> --force` only after accepting that existing skill files may be overwritten.
- Do not silently force-overwrite user edits. Do not claim installation succeeded until the installer reports success and the target host can discover the four expected IDs.

### Terminal policy and failure handling

If an agent host denies terminal/network execution, the agent must not try to bypass sandbox policy. It must not fall back to a full repository clone or ask the user to download the repository and find a local path as the default remedy. It should request approval for the exact remote-install command when the host exposes an approval flow. If execution remains prohibited, explain that installation is blocked by the host policy and point to the host's official skill/plugin installation UI where available. This limitation belongs to the host, not to the skill package.

## Native invocation

| Host | Normal skill invocation | Repository command aliases |
|---|---|---|
| Codex | `$ryu-animation`, `$ryu-games-3d`, `$ryu-design-blender`, `$ryu-clone` | Not provided; use native skill IDs |
| Claude Code | `/ryu-animation`, `/ryu-games-3d`, `/ryu-design-blender`, `/ryu-clone` | Uppercase `/RyuAnimation`, `/RyuGames3D`, `/RyuDesignBlender`, `/RyuClone` aliases are supplied under `.claude/commands/` for repository/installer use |
| Antigravity | `/ryu-animation`, `/ryu-games-3d`, `/ryu-design-blender`, `/ryu-clone` | Uses lowercase native skill IDs |
| OpenCode | Native skill IDs; agent can load them from its skill source | Uppercase aliases are supplied under `.opencode/commands/` for repository/installer use |

The remote `gh skill install` path installs Agent Skills. It does not install the repository's separate uppercase custom-command alias files. Those aliases are optional convenience commands, not prerequisites for using the skills. OpenCode's native skill invocation is `@skill-id` (e.g. `@ryu-animation`), not a slash command.

## Codex native fallback

Codex includes `$skill-installer`, which can be prompted to download skills from other repositories. When GitHub CLI is unavailable, ask it to install the four IDs from `Ryukinnn/3d-engineering`. This still depends on the host allowing the required network and filesystem operations.

## Local maintainer installer

The repository's Bash and PowerShell installers remain available for maintainers who already have the source tree. They install four skills and optional Claude Code/OpenCode aliases. Changed managed folders are backed up automatically; identical folders are skipped. The `--force` / `-Force` switches are retained for command-line compatibility and do not disable backups.

## Runtime honesty

Agent Skills provide instructions, references, templates, and optional scripts. They do not grant a missing DCC, game engine, browser, API key, background process, GPU, or permission. Every skill must inspect the host's actual capabilities before tool use and distinguish an authored plan from a completed/verified artifact.

## Official host references

- [Codex / ChatGPT skills](https://learn.chatgpt.com/docs/build-skills)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Antigravity skills](https://antigravity.google/docs/skills/)
- [OpenCode skills](https://opencode.ai/docs/skills/)
- [GitHub CLI `gh skill install`](https://cli.github.com/manual/gh_skill_install)
