# Getting Started

Three steps: install the plugin, connect your AI agent, ask for something.

<img src="images/cli-terminal.svg" alt="Terminal: npm install -g unity-mcp-cli, install-plugin, login, open, wait-for-ready, setup-skills" width="100%">

> **Important:** the Unity project path must not contain spaces: `C:/Projects/MyGame` works, `C:/My Projects/MyGame` does not.

## 1. Install the plugin

Pick one (details in the [Installation Guide](Installation-Guide)):

- **Installer:** download [AI-Game-Dev-Installer.unitypackage](https://github.com/IvanMurzak/Unity-MCP/releases/latest/download/AI-Game-Dev-Installer.unitypackage) and import it into your project (double-click it, or `Assets > Import Package > Custom Package`).
- **CLI** (no Editor needed, Node.js 22.14+):

```bash
npm install -g unity-mcp-cli
unity-mcp-cli install-plugin ./MyGame
unity-mcp-cli login            # browser sign-in to ai-game.dev, once per machine
unity-mcp-cli open ./MyGame    # opens Unity and connects
```

## 2. Connect your AI agent

Open **Window > AI Game Dev** in Unity (`Ctrl+Alt+A`). If you installed without the CLI, click **Authorize** there once to sign in for Cloud mode. Then choose your agent and click:

- **Auto-generate skills** (recommended): writes skill files the agent loads on demand, or
- **Configure MCP**: writes the agent's MCP config file.

From a terminal, the same thing:

```bash
unity-mcp-cli setup-skills claude-code ./MyGame
unity-mcp-cli setup-mcp claude-code ./MyGame
unity-mcp-cli setup-mcp --list      # every supported agent id
```

Any agent that supports MCP works. If yours is not in the list, copy the JSON shown in the window into its MCP config.

## 3. Ask

Restart the agent after configuring it, then try:

```text
Explain my scene hierarchy
Create 3 cubes in a circle with radius 2
Create a metallic golden material and put it on a new sphere
Read the console and fix the compile errors
Run all EditMode tests and report the failures
```

The agent picks the tools itself; for scene work it uses `rql-query` and `rql-mutate`. Check the connection any time with:

```bash
unity-mcp-cli status ./MyGame
```

## Next

- [Configuration](Configuration): Cloud vs Custom connection, which tools the agent sees.
- [AI Tools Reference](AI-Tools-Reference): what the agent can do.
- [Examples and Tutorials](Examples-and-Tutorials): more prompts and RQL one-liners.
- Problems? [Troubleshooting](Troubleshooting).
