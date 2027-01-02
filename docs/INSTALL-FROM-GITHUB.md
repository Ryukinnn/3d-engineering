# Install 3D Engineering directly from GitHub

This is the recommended installation path for normal users. **You do not need to clone the repository, download a ZIP, or provide an agent with a local folder path.** The installer fetches the four skill directories from the public GitHub repository.

## Requirements

- GitHub CLI **v2.91.0 or newer**.
- Network access to GitHub.
- A host terminal policy that allows the specific installation command.

The `gh skill` command is currently a GitHub CLI public-preview feature; its options and supported host IDs may change. Check the [official install manual](https://cli.github.com/manual/gh_skill_install) before relying on older CLI builds.

## Install all four skills for one agent

Use one command for the host you are installing into. These examples install globally for the current user. GitHub CLI v2.91.0 is the minimum because this repository stores its source in a hidden `.agents/` directory and the 2.91 release added hidden-directory discovery plus expanded agent-host support.

### Codex

```bash
gh skill install Ryukinnn/3d-engineering --all --allow-hidden-dirs --agent codex --scope user
```

### Claude Code

```bash
gh skill install Ryukinnn/3d-engineering --all --allow-hidden-dirs --agent claude-code --scope user
```

### Antigravity

```bash
gh skill install Ryukinnn/3d-engineering --all --allow-hidden-dirs --agent antigravity --scope user
```

### OpenCode

```bash
gh skill install Ryukinnn/3d-engineering --all --allow-hidden-dirs --agent opencode --scope user
```

For a workspace-only installation, replace `--scope user` with `--scope project` while the terminal is opened in the target workspace. The repository's source is under the hidden path `.agents/skills/`, so **keep `--allow-hidden-dirs`**. The `--all` option is what tells GitHub CLI to install all four discovered skills instead of prompting for only one.

## First-time install versus update

For a clean first-time installation, use the commands above without `--force`.

For a later update:

1. When skills were installed with GitHub CLI and carry repository provenance metadata, check changes first with:

   ```bash
   gh skill update --dry-run
   ```

   Then update only these source-tracked skill IDs: `ryu-animation ryu-games-3d ryu-design-blender ryu-clone`. Use `gh skill update --all` only when updating every managed skill from every repository is intended.

2. When older skills were installed by another method and have no GitHub provenance metadata, GitHub CLI may not know their original source. Review any local edits and back up custom changes first. Only then use the same install command with `--force`, for example:

   ```bash
   gh skill install Ryukinnn/3d-engineering --all --allow-hidden-dirs --agent codex --scope user --force
   ```

   `--force` overwrites existing skill files without prompting. Do not use it when local customizations must be preserved.

GitHub CLI supports the `--all`, `--allow-hidden-dirs`, `--agent`, `--scope`, and `--force` options documented in its [official manual](https://cli.github.com/manual/gh_skill_install).

## Native skill names after installation

| Host | Invoke |
|---|---|
| Codex | `$ryu-animation`, `$ryu-games-3d`, `$ryu-design-blender`, `$ryu-clone` |
| Claude Code | `/ryu-animation`, `/ryu-games-3d`, `/ryu-design-blender`, `/ryu-clone` |
| Antigravity | `/ryu-animation`, `/ryu-games-3d`, `/ryu-design-blender`, `/ryu-clone` |
| OpenCode | `@ryu-animation`, `@ryu-games-3d`, `@ryu-design-blender`, `@ryu-clone` |

The uppercase custom commands `/RyuAnimation`, `/RyuGames3D`, `/RyuDesignBlender`, and `/RyuClone` are separate repository/installer aliases for Claude Code and OpenCode. A remote `gh skill install` installs the four native Agent Skills; it does not copy those optional command-alias files.

For OpenCode, the native skill mechanism is `@skill-id` (for example, `@ryu-animation`), not an uppercase slash command. The uppercase slash aliases are separate custom commands.

## Codex native fallback

Codex includes the built-in `$skill-installer` skill and its official documentation says it can be prompted to download skills from other repositories. When the GitHub CLI is unavailable, ask `$skill-installer` to install all four named skill IDs from `Ryukinnn/3d-engineering`. It must not stop after installing only the first two. This route is still subject to the host's network and file-write permissions; it does not bypass them.

## When an agent is blocked by terminal policy

An AI agent cannot bypass a host's terminal sandbox or approval policy. If the host blocks execution:

- The agent should request approval for the exact `gh skill install` command above, if an approval flow exists.
- It must not silently attempt a different command to bypass the restriction.
- It must not make a full `git clone` the default fallback.
- It must not tell a normal user to download the repository and hunt for local folders.
- If the host continues to prohibit execution, the agent must report that the host blocked installation and direct the user to the official skill/plugin UI supported by that host. It must not claim the skills were installed.

This is a host permission limitation, not a missing file in the repository.

## Local maintainer path

The existing `scripts/install.sh` and `scripts/install.ps1` remain available for maintainers who already have the repository source tree. They are not a prerequisite for public users. They install the four skill folders and optional Claude Code/OpenCode aliases, automatically backing up changed managed destinations and skipping identical ones.

## Official references

- [GitHub CLI: install Agent Skills](https://cli.github.com/manual/gh_skill_install)
- [GitHub CLI: update Agent Skills](https://cli.github.com/manual/gh_skill_update)
- [Codex skill discovery and installation](https://learn.chatgpt.com/docs/build-skills)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Antigravity skills](https://antigravity.google/docs/skills/)
- [OpenCode skills](https://opencode.ai/docs/skills/)
