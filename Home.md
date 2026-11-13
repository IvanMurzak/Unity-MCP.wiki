<div align="center">

<img src="images/hero.svg" alt="Unity MCP: AI skills, MCP tools and a CLI for the Unity Editor and Runtime" width="100%">

[![OpenUPM](https://img.shields.io/npm/v/com.ivanmurzak.unity.mcp?label=OpenUPM&registry_uri=https://package.openupm.com&labelColor=333A41 'OpenUPM package')](https://openupm.com/packages/com.ivanmurzak.unity.mcp/)
[![npm](https://img.shields.io/npm/v/unity-mcp-cli?label=unity-mcp-cli&labelColor=333A41 'npm package')](https://www.npmjs.com/package/unity-mcp-cli)
[![Docker Image](https://img.shields.io/docker/image-size/aigamedeveloper/mcp-server/latest?label=Docker%20Image&logo=docker&labelColor=333A41 'Docker Image')](https://hub.docker.com/r/aigamedeveloper/mcp-server)
[![r](https://github.com/IvanMurzak/Unity-MCP/workflows/release/badge.svg 'Tests Passed')](https://github.com/IvanMurzak/Unity-MCP/actions/workflows/release.yml)
[![Discord](https://img.shields.io/badge/Discord-Join-7289da?logo=discord&logoColor=white&labelColor=333A41 'Join')](https://discord.gg/cfbdMZX99G)
[![License](https://img.shields.io/github/license/IvanMurzak/Unity-MCP?label=License&labelColor=333A41)](https://github.com/IvanMurzak/Unity-MCP/blob/main/LICENSE)

</div>

**Unity MCP** (AI Game Developer) connects AI agents such as Claude Code, Codex, Cursor, GitHub Copilot and Gemini
to the Unity Editor and to your built game through the [Model Context Protocol](https://modelcontextprotocol.io/).
The agent reads and changes scenes, assets and settings, writes and runs C#, runs tests and takes screenshots.
It is free and open source (Apache-2.0), for Unity **2022.3** and newer.

## How it works

<img src="images/architecture.svg" alt="AI agent talks MCP to GameDev-MCP-Server, which talks SignalR to the Unity plugin, which calls the Unity API on the main thread" width="100%">

Since 1.0.0 most Editor work goes through **RQL**, a query language over the Editor's data: `rql-query` reads,
`rql-mutate` changes and `rql-schema` describes what is available. A few focused tools cover screenshots, C#
execution, tests and packages. See [AI Tools Reference](AI-Tools-Reference).

## Start here

| Page | What it covers |
| --- | --- |
| [Getting Started](Getting-Started) | From zero to the first AI-driven change in a few minutes |
| [Installation Guide](Installation-Guide) | Installer, `unity-mcp-cli`, OpenUPM, extensions, updates |
| [Configuration](Configuration) | The AI Game Dev window, Cloud and Custom modes, tool visibility, overrides |
| [Server Setup](Server-Setup) | The shared GameDev-MCP-Server: automatic, binary or Docker |
| [AI Tools Reference](AI-Tools-Reference) | Every built-in tool, RQL sources, tools removed in 1.0.0 |
| [Custom Tools Development](Custom-Tools-Development) | Turn any C# method into an MCP tool |
| [API Reference](API-Reference) | Attributes, threading, runtime (in-game) API |
| [Examples and Tutorials](Examples-and-Tutorials) | Prompts and RQL one-liners for everyday tasks |
| [Troubleshooting](Troubleshooting) · [FAQ](FAQ) | Common problems and questions |
| [Contributing](Contributing) | Build, test and send a pull request |

## Links

- Repository: [IvanMurzak/Unity-MCP](https://github.com/IvanMurzak/Unity-MCP) ·
  [README](https://github.com/IvanMurzak/Unity-MCP/blob/main/README.md) ·
  [CLI README](https://github.com/IvanMurzak/Unity-MCP/blob/main/cli/README.md)
- MCP server: [IvanMurzak/GameDev-MCP-Server](https://github.com/IvanMurzak/GameDev-MCP-Server)
- Tools registry online: [ai-game.dev/docs/tools](https://ai-game.dev/docs/tools)
- Community: [Discord](https://discord.gg/cfbdMZX99G) · [Issues](https://github.com/IvanMurzak/Unity-MCP/issues)
