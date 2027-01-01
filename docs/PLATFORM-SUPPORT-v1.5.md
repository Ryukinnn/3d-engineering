# v1.5.0 target-agent support

The four portable Agent Skills are the source of truth:

- `ryu-animation`
- `ryu-games-3d`
- `ryu-design-blender`
- `ryu-clone`

Target agents remain Codex, Claude Code, Antigravity, and OpenCode. The portable skill IDs are lowercase. Human-facing uppercase aliases are generated only for hosts that support repository custom commands.

| Host | Skill source / discovery | Human-facing invocation |
|---|---|---|
| Codex | `.agents/skills/` | Explicit invocation: `$ryu-animation`, `$ryu-games-3d`, `$ryu-design-blender`, `$ryu-clone`; `/skills` opens the skill picker/list. |
| Claude Code | `.claude/skills/` when installed natively; legacy/custom commands under `.claude/commands/` | Native skill IDs can be invoked as `/ryu-animation` etc.; the four project uppercase aliases remain `/RyuAnimation`, `/RyuGames3D`, `/RyuDesignBlender`, `/RyuClone`. |
| Antigravity | `.agents/skills/` workspace skills | Antigravity App and CLI: `/<skill-name>` using the lowercase ID, e.g. `/ryu-animation`. CLI can use `/skills reload` after changing skill files. IDE-extension support depends on the specific surface/version. |
| OpenCode | `.opencode/skills/` or compatible `.agents/skills/`; commands under `.opencode/commands/` | Native skill IDs appear as lowercase slash skills (e.g. `/ryu-animation`); four uppercase project command aliases remain available. |

Codex explicit invocation uses `$skill-name`; the `/skills` command displays the skill picker. Antigravity App/CLI directly exposes lowercase slash skills and the CLI uses `/skills reload` to refresh changed skills. Claude Code and OpenCode retain the project uppercase aliases while the portable lowercase skill IDs remain available where their native skill loaders expose them.

The install scripts preserve the existing `auto`, `all`, and per-host targets. They copy the four skill folders and the appropriate command aliases. They do not install Blender, Meshy, Sculta, an engine, a plugin, an MCP server, a browser connector, or a scheduler. They do not overwrite existing destinations unless the user explicitly passes the installer's force option; existing folders are backed up first.

## Runtime honesty

Agent Skills are instructions, references, templates, and optional scripts. A skill does not grant an AI agent a missing DCC, game engine, browser, API key, background process, GPU, or permission. Every skill must inspect the host's actual capabilities before tool use and distinguish an authored plan from a completed/verified artifact.

## Official host references

- Codex / ChatGPT skills: https://learn.chatgpt.com/docs/build-skills
- Claude Code skills and command compatibility: https://code.claude.com/docs/en/skills
- Antigravity skills: https://antigravity.google/docs/skills/
- OpenCode skills: https://opencode.mintlify.app/skills
- OpenCode custom commands: https://opencode.mintlify.app/commands
