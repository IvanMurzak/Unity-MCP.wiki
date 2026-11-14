# Troubleshooting

Start with one command; it shows whether Unity runs, whether the local server answers, and whether the configured (for example cloud) server is reachable:

```bash
unity-mcp-cli status ./MyGame
```

Add `--verbose` to any CLI command for diagnostic output.

## The agent has no Unity tools

1. Unity is open and the AI Game Dev window shows the connection as connected.
2. The agent was configured for this project (**Configure MCP** / **Auto-generate skills**, or `unity-mcp-cli setup-mcp <agent> ./MyGame`).
3. Restart the agent after configuring it; many clients read MCP config only at start.
4. The tool may be hidden: check with `unity-mcp-cli configure ./MyGame --list`.

## Cloud mode does not connect

- Sign in: **Authorize** in the AI Game Dev window, or `unity-mcp-cli login` (use `--force` to sign in again).
- `status` exits with `7` when the server is unreachable.

## Local server does not start (Custom mode)

- The binary downloads to `Library/mcp-server/<rid>/` on first use; check the Unity Console for download errors, or run `Tools/AI Game Developer/Server/Download Binaries`.
- Read the server logs: `Tools/AI Game Developer/Server/Open Logs`.
- `host` in the config file is used only in Custom mode; switch the mode in the window.
- The port comes from the project path (see [Server Setup](Server-Setup#automatic-local-custom-mode)). If something else uses it, set another URL in the window.

## Calls hang or time out

- **A modal dialog** (save prompt, "Enter Safe Mode?") blocks the main thread. List and answer it: `unity-mcp-cli dialog ./MyGame` and `unity-mcp-cli dialog ./MyGame --press "Don't Save"`.
- **Compilation or domain reload** briefly disconnects the plugin; it reconnects on its own. CLI exit code `17` (`BUSY`) means retry later.
- **Long operations** (builds, big imports): raise the tool timeout in the window, or the server's `--tool-timeout` / `MCP_PLUGIN_TOOL_TIMEOUT`.

## Old tool names fail

Tutorials for versions before 1.0.0 use IDs like `gameobject-create` or `console-get-logs`. They were replaced by RQL: see [AI Tools Reference](AI-Tools-Reference#tools-removed-in-100).

## Compile errors in the project

Tools need a project that compiles. See the errors with `unity-mcp-cli compile ./MyGame`. If the plugin itself is broken, `unity-mcp-cli test` still runs tests through Unity's `-runTests` without it.

## Project path with spaces

Not supported (see the [requirements](Installation-Guide)). Move the project to a path without spaces.

## Reset

1. `Tools/AI Game Developer/Reset Config` (or close Unity and delete `UserSettings/AI-Game-Developer-Config.json`).
2. `Tools/AI Game Developer/Server/Delete Binaries`, then reopen the project.
3. Reconfigure the agent.

## Still stuck

Ask on [Discord](https://discord.gg/cfbdMZX99G) or open a [GitHub issue](https://github.com/IvanMurzak/Unity-MCP/issues) with the Unity version, plugin version, OS, the `unity-mcp-cli status --verbose` output and the Unity Console errors.
