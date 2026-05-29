<div align="center">

  <h1>AI Game Developer — <i>Unity MCP</i></h1>

[![MCP](https://badge.mcpx.dev 'MCP Server')](https://modelcontextprotocol.io/introduction)
[![OpenUPM](https://img.shields.io/npm/v/com.ivanmurzak.unity.mcp?label=OpenUPM&registry_uri=https://package.openupm.com&labelColor=333A41 'OpenUPM package')](https://openupm.com/packages/com.ivanmurzak.unity.mcp/)
[![Docker Image](https://img.shields.io/docker/image-size/ivanmurzakdev/unity-mcp-server/latest?label=Docker%20Image&logo=docker&labelColor=333A41 'Docker Image')](https://hub.docker.com/r/ivanmurzakdev/unity-mcp-server)
[![Unity Editor](https://img.shields.io/badge/Editor-X?style=flat&logo=unity&labelColor=333A41&color=2A2A2A 'Unity Editor supported')](https://unity.com/releases/editor/archive)
[![Unity Runtime](https://img.shields.io/badge/Runtime-X?style=flat&logo=unity&labelColor=333A41&color=2A2A2A 'Unity Runtime supported')](https://unity.com/releases/editor/archive)
[![r](https://github.com/IvanMurzak/Unity-MCP/workflows/release/badge.svg 'Tests Passed')](https://github.com/IvanMurzak/Unity-MCP/actions/workflows/release.yml)</br>
[![Discord](https://img.shields.io/badge/Discord-Join-7289da?logo=discord&logoColor=white&labelColor=333A41 'Join')](https://discord.gg/cfbdMZX99G)
[![OpenUPM](https://img.shields.io/badge/dynamic/json?labelColor=333A41&label=Downloads&query=%24.downloads&suffix=%2Fmonth&url=https%3A%2F%2Fpackage.openupm.com%2Fdownloads%2Fpoint%2Flast-month%2Fcom.ivanmurzak.unity.mcp)](https://openupm.com/packages/com.ivanmurzak.unity.mcp/)
[![Stars](https://img.shields.io/github/stars/IvanMurzak/Unity-MCP 'Stars')](https://github.com/IvanMurzak/Unity-MCP/stargazers)
[![License](https://img.shields.io/github/license/IvanMurzak/Unity-MCP?label=License&labelColor=333A41)](https://github.com/IvanMurzak/Unity-MCP/blob/main/LICENSE)
[![Stand With Ukraine](https://raw.githubusercontent.com/vshymanskyy/StandWithUkraine/main/badges/StandWithUkraine.svg)](https://stand-with-ukraine.pp.ua)

<img src="https://github.com/IvanMurzak/Unity-MCP/raw/main/docs/img/promo/ai-developer-banner-glitch.gif" alt="AI Game Developer" title="AI Game Developer — Unity MCP" width="100%">

</div>

**Unity-MCP** (v0.76.1) is a powerful bridge connecting **Unity** with modern AI models through the **Model Context Protocol (MCP)**.
It allows LLMs (like Claude, Gemini, OpenAI) to **see, understand, and control** your Unity project in real-time.

> **Unlike simple chat assistants, Unity-MCP runs _inside_ your Unity Editor and compiled games.**
> It empowers AI to write code, manipulate objects, manage scenes, and even debug your game while you play.

---

## Key Features

### For Game Developers
- **Supercharged Workflow**: Ask AI to "create a 3x3 grid of cubes" or "setup a lighting scene" and watch it happen instantly.
- **71 Tools, 46 Prompts, 1 Resource**: Built-in capabilities across [13 tool categories](AI-Tools-Reference) — Assets, GameObject, Scene, Editor, Script, Package, Object, Reflection, Screenshot, Console, Tests, Type, and Profiler.
- **Custom Tools**: Create your own [MCP tools, prompts, and resources](Custom-Tools-Development) with simple C# attributes.
- **Package Manager**: Install, remove, search, and list Unity packages using natural language.
- **Reflection**: AI can find and execute *any* C# method in your project, even private ones or those in DLLs.
- **14 AI Clients**: Built-in configurators for Claude Code, Claude Desktop, Cursor, GitHub Copilot, VS Code Copilot, Gemini, Rider, and [more](Getting-Started).

### For AI Researchers & Hobbyists
- **Runtime Agents**: Embed AI into your built games via `UnityMcpPluginRuntime`.
- **Universal Compatibility**: Works with any MCP-compliant client via stdio or streamable HTTP transport.
- **Docker Support**: Run the MCP Server in Docker for cloud-based AI agents.

---

## How It Works

Unity-MCP uses a client-server-plugin architecture:

1. **MCP Client**: Your AI interface (e.g., Claude Desktop, Cursor).
2. **MCP Server**: A standalone .NET bridge (auto-downloaded by the plugin, or Docker). Translates MCP protocol to SignalR.
3. **Unity Plugin**: Executes commands inside the engine on the main thread.

```
MCP Client (Claude/Cursor/etc.)
        ↕ stdio or streamableHttp
  Unity-MCP-Server  (ASP.NET Core)
        ↕ SignalR (port 20000-29999)
  Unity-MCP-Plugin  (Unity Editor/Runtime)
        ↕ Unity API (main thread)
      Unity Engine
```

The port is deterministic — computed as SHA256 of your project path, mapped to range 20000-29999. The server binary is auto-downloaded to `Library/mcp-server/{platform}/` and auto-started when Unity opens.

---

## Documentation

### Getting Started
- **[Installation Guide](Installation-Guide)**: Install the Unity plugin (Unity 2022.3+).
- **[Getting Started](Getting-Started)**: Connect your first AI client in minutes.
- **[Configuration](Configuration)**: Port, config file, and AI client settings.

### References
- **[AI Tools Reference](AI-Tools-Reference)**: Complete list of 71 tools, 46 prompts, and 1 resource.
- **[API Reference](API-Reference)**: Architecture, attributes, and extension patterns.
- **[Custom Tools](Custom-Tools-Development)**: How to write your own tools, prompts, and resources.
- **[Server Setup](Server-Setup)**: Manual server deployment and Docker.

### Help
- **[Examples & Tutorials](Examples-and-Tutorials)**: Practical workflows and use cases.
- **[Troubleshooting](Troubleshooting)**: Common issues and solutions.
- **[FAQ](FAQ)**: Frequently asked questions.
- **[Contributing](Contributing)**: How to contribute to Unity-MCP.

---

## Community

- **Star on GitHub**: [IvanMurzak/Unity-MCP](https://github.com/IvanMurzak/Unity-MCP)
- **Join Discord**: [Ivan Murzak Dev](https://discord.gg/cfbdMZX99G)
- **Report Issues**: [GitHub Issues](https://github.com/IvanMurzak/Unity-MCP/issues)
