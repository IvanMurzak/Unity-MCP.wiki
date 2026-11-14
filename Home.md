<div align="center">

<p><img src="images/hero.svg" alt="Unity MCP: AI skills, MCP tools and a CLI for the Unity Editor and Runtime" width="100%"></p>

[![OpenUPM](https://img.shields.io/npm/v/com.ivanmurzak.unity.mcp?label=OpenUPM&registry_uri=https://package.openupm.com&color=2F6F9F&style=for-the-badge&labelColor=0F172A&logoColor=white)](https://openupm.com/packages/com.ivanmurzak.unity.mcp/) [![CLI](https://img.shields.io/npm/v/unity-mcp-cli?label=CLI&logo=npm&color=BE185D&style=for-the-badge&labelColor=0F172A&logoColor=white)](https://www.npmjs.com/package/unity-mcp-cli) [![Docker](https://img.shields.io/docker/v/aigamedeveloper/mcp-server?sort=semver&label=Docker&logo=docker&color=2F6F9F&style=for-the-badge&labelColor=0F172A&logoColor=white)](https://hub.docker.com/r/aigamedeveloper/mcp-server) [![Unity](https://img.shields.io/badge/Unity-2022.3%2B-0E7490?logo=unity&style=for-the-badge&labelColor=0F172A&logoColor=white)](https://unity.com/releases/editor/archive)<br>
[![Release](https://img.shields.io/github/actions/workflow/status/IvanMurzak/Unity-MCP/release.yml?label=Release&logo=github&color=15803D&style=for-the-badge&labelColor=0F172A&logoColor=white)](https://github.com/IvanMurzak/Unity-MCP/actions/workflows/release.yml) [![Discord](https://img.shields.io/badge/Discord-Join-5865F2?logo=discord&style=for-the-badge&labelColor=0F172A&logoColor=white)](https://discord.gg/cfbdMZX99G) [![License](https://img.shields.io/github/license/IvanMurzak/Unity-MCP?label=License&color=047857&style=for-the-badge&labelColor=0F172A&logoColor=white)](https://github.com/IvanMurzak/Unity-MCP/blob/main/LICENSE) [![Stand with Ukraine](https://raw.githubusercontent.com/IvanMurzak/IvanMurzak/main/images/ukraine/flag-badge.svg)](https://stand-with-ukraine.pp.ua)

</div>

**Unity MCP** (AI Game Developer) connects AI agents such as Claude Code, Codex, Cursor, GitHub Copilot and Gemini to the Unity Editor and to your built game through the [Model Context Protocol](https://modelcontextprotocol.io/). The agent reads and changes scenes, assets and settings, writes and runs C#, runs tests and takes screenshots. It is free for game development, commercial games included, and open source (Apache-2.0; see the [FAQ](FAQ#is-it-free) for the RQL and Code-Exec license), for Unity **2022.3** and newer.

## Features

<p>
✅ <b>RQL</b> — read and change scenes, assets and settings with one query language<br>
✅ <b>C# and tests</b> — write scripts, run C# with Roslyn, run EditMode/PlayMode tests<br>
✅ <b>Screenshots</b> — let the agent see the Scene View, Game View or one object<br>
✅ <b>Skills or MCP</b> — auto-generate skills or configure MCP for popular AI agents<br>
✅ <b>CLI</b> — install, open, test and query projects from a terminal<br>
✅ <b>Runtime</b> — run AI tools inside your built game<br>
✅ <b>Extensible</b> — turn any C# method into a tool with one attribute
</p>

## How it works

<img src="images/architecture.svg" alt="AI agent talks MCP to GameDev-MCP-Server, which talks SignalR to the Unity plugin, which calls the Unity API on the main thread" width="100%">

Since 1.0.0 most Editor work goes through **RQL**, a query language over the Editor's data: `rql-query` reads, `rql-mutate` changes and `rql-schema` describes what is available. A few focused tools cover screenshots, C# execution, tests and packages. Together they let the agent do virtually anything you can do in the Unity Editor (see the prompts in [Examples and Tutorials](Examples-and-Tutorials)). The tools are compact by design, so the agent needs fewer calls and tokens: see [AI Tools Reference](AI-Tools-Reference).

## Start here

- [Getting Started](Getting-Started) — first AI-driven change in a few minutes
- [Installation Guide](Installation-Guide) — installer, `unity-mcp-cli`, OpenUPM, extensions, updates
- [Configuration](Configuration) — Cloud and Custom modes, tool visibility, overrides
- [Server Setup](Server-Setup) — the shared GameDev-MCP-Server: automatic, binary or Docker
- [AI Tools Reference](AI-Tools-Reference) — every built-in tool and RQL source
- [Custom Tools Development](Custom-Tools-Development) — turn any C# method into an MCP tool
- [API Reference](API-Reference) — attributes, threading, runtime (in-game) API
- [Examples and Tutorials](Examples-and-Tutorials) — prompts and RQL one-liners for everyday tasks
- [Troubleshooting](Troubleshooting) · [FAQ](FAQ) · [Contributing](Contributing)

## Links

- Repository: [IvanMurzak/Unity-MCP](https://github.com/IvanMurzak/Unity-MCP) · [README](https://github.com/IvanMurzak/Unity-MCP/blob/main/README.md) · [CLI README](https://github.com/IvanMurzak/Unity-MCP/blob/main/cli/README.md)
- MCP server: [IvanMurzak/GameDev-MCP-Server](https://github.com/IvanMurzak/GameDev-MCP-Server)
- Tools registry online: [ai-game.dev/docs/tools](https://ai-game.dev/docs/tools)
- Community: [Discord](https://discord.gg/cfbdMZX99G) · [Issues](https://github.com/IvanMurzak/Unity-MCP/issues)
