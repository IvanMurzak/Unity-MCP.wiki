# FAQ

### What is Unity MCP?

A Unity package (`com.ivanmurzak.unity.mcp`) plus a CLI (`unity-mcp-cli`) that let AI agents work in the Unity Editor and in built games through the Model Context Protocol. See [Home](Home).

### Is it free?

Yes, for game development, commercial games included. The plugin, the CLI and the server are open source under Apache-2.0. The plugin uses [RQL](https://github.com/IvanMurzak/RQL) and [Code-Exec](https://github.com/IvanMurzak/Code-Exec), licensed under PolyForm Shield 1.0.0: that license restricts only companies that build competing AI tools for game development, so game developers can use everything freely.

### Which AI agents work?

Any MCP client. The AI Game Dev window and `unity-mcp-cli setup-mcp` configure Claude Code, Claude Desktop, Codex, Cursor, Gemini, GitHub Copilot (VS Code, Visual Studio, CLI), Rider, Cline, OpenCode, Antigravity, Unity AI and more; `unity-mcp-cli setup-mcp --list` prints the current list.

### Which Unity versions?

2022.3 and newer, including Unity 6.

### Skills or MCP: which should I use?

Skills (**Auto-generate skills** in the window, or `unity-mcp-cli setup-skills`) are recommended when your agent supports them: the agent loads tool instructions only when it needs them. MCP configuration works with every client.

### Where did `gameobject-create`, `scene-save` and the other tools go?

Version 1.0.0 replaced them with RQL (`rql-query`, `rql-mutate`, `rql-schema`). The mapping is in [AI Tools Reference](AI-Tools-Reference#tools-removed-in-100).

### Do I have to run a server?

No. In Cloud mode (the default) the plugin connects to `https://ai-game.dev/mcp`; in Custom mode it can download and start the local [GameDev-MCP-Server](Server-Setup) itself. Cloud is the default because it needs no open ports and avoids port conflicts with other programs; it is free.

### What does the cloud relay store?

The relay is stateless: it routes tool calls between your AI client and the Editor without inspecting or persisting their contents. It does not collect your conversations, source code, project files, assets or scene data. It records MCP event metadata (event type, timing, status, session identifiers, the tool, prompt or resource name, and error details); request logs and these events are used within a rolling 90-day window. The [Privacy Policy](https://ai-game.dev/legal/privacy) is the authority.

### Do I need an ai-game.dev account?

Cloud mode uses one: click **Authorize** in the AI Game Dev window, or run `unity-mcp-cli login`; either signs in through the browser once per machine. Custom mode with a local or self-hosted server works without it.

### Does it work in a built game?

Yes. Initialize `UnityMcpPluginRuntime` in your game and register your own tools; see [API Reference](API-Reference#runtime-in-game).

### Can I add my own tools?

Yes, with `[AiToolType]` and `[AiTool]` on any C# method: [Custom Tools Development](Custom-Tools-Development).

### Can I hide tools?

Yes: in the window, with `tool-set-visibility`, or `unity-mcp-cli configure <path> --disable-tools <ids>`. A hidden tool is not listed to the agent but still runs when called by name. See [Configuration](Configuration#which-tools-the-agent-sees).

### Where are the settings?

`UserSettings/AI-Game-Developer-Config.json` in the project, edited through **Window > AI Game Dev**.

### Where do I get help?

[Troubleshooting](Troubleshooting), [Discord](https://discord.gg/cfbdMZX99G), [GitHub Issues](https://github.com/IvanMurzak/Unity-MCP/issues).
