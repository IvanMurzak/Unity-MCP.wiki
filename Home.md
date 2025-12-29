# ✨ AI Game Developer — Unity MCP

<div align="center">

[![MCP](https://badge.mcpx.dev?type=server 'MCP Server')](https://modelcontextprotocol.io/introduction)
[![OpenUPM](https://img.shields.io/npm/v/com.ivanmurzak.unity.mcp?label=OpenUPM&registry_uri=https://package.openupm.com&labelColor=333A41 'OpenUPM package')](https://openupm.com/packages/com.ivanmurzak.unity.mcp/)
[![Docker Image](https://img.shields.io/docker/image-size/ivanmurzakdev/unity-mcp-server/latest?label=Docker%20Image&logo=docker&labelColor=333A41 'Docker Image')](https://hub.docker.com/r/ivanmurzakdev/unity-mcp-server)
[![Unity Editor](https://img.shields.io/badge/Editor-2022.3%2B-blue?style=flat&logo=unity&labelColor=333A41 'Unity Editor supported')](https://unity.com/releases/editor/archive)
[![License](https://img.shields.io/github/license/IvanMurzak/Unity-MCP?label=License&labelColor=333A41)](https://github.com/IvanMurzak/Unity-MCP/blob/main/LICENSE)
[![Discord](https://img.shields.io/badge/Discord-Join-7289da?logo=discord&logoColor=white&labelColor=333A41 'Join')](https://discord.gg/cfbdMZX99G)

<img src="https://github.com/IvanMurzak/Unity-MCP/raw/main/docs/img/promo/ai-developer-banner.jpg" alt="AI work" title="Level building" width="100%">

</div>

**Unity-MCP** is a powerful bridge connecting **Unity** with modern AI models through the **Model Context Protocol (MCP)**.
It allows LLMs (like Claude, Gemini, OpenAI) to **see, understand, and control** your Unity project in real-time.

> **Unlike simple chat assistants, Unity-MCP runs _inside_ your Unity Editor and compiled games.**
> It empowers AI to write code, manipulate objects, manage scenes, and even debug your game while you play.

---

## 🚀 Key Features

### For Game Developers
- **⚡ Supercharged Workflow**: Ask AI to "create a 3x3 grid of cubes" or "setup a lighting scene" and watch it happen instantly.
- **🛠️ 100+ Native Tools**: Built-in capabilities for [all major Unity systems](AI-Tools-Reference) (GameObjects, Components, Physics, UI, etc.).
- **🧩 Custom Tools**: Create your own [MCP Tools with a single C# attribute](Custom-Tools-Development).
- **📦 Package Manager**: Install and manage Unity packages using natural language.
- **🔍 Reflection**: AI can find and execute *any* C# method in your project, even private ones or those in DLLs.

### For AI Researchers & Hobbyists
- **🧠 Runtime Agents**: Embed AI into your built games. Create NPCs that can control the game world.
- **🔌 Universal Compatibility**: Works with **Claude Desktop**, **Cursor**, **Windsurf**, or any MCP-compliant client.
- **🐳 Docker Support**: Run the MCP Server in Docker for cloud-based AI agents.

---

## 🏗️ How It Works

Unity-MCP uses a client-server-plugin architecture:

1.  **MCP Client**: Your AI interface (e.g., Claude Desktop, Cursor).
2.  **MCP Server**: A standalone bridge (executable or Docker) that translates requests.
3.  **Unity Plugin**: A lightweight Unity package that executes commands inside the engine.

```mermaid
graph LR
    A[AI Client\n(Claude/Cursor)] <-->|MCP Protocol| B[MCP Server\n(.NET/Docker)]
    B <-->|WebSockets/TCP| C[Unity Plugin\n(Editor/Runtime)]
```

---

## 📚 Documentation

### 🏁 Getting Started
- **[Installation Guide](Installation-Guide)**: Set up Unity-MCP in 5 minutes.
- **[Getting Started](Getting-Started)**: Connect your first AI client.
- **[Configuration](Configuration)**: Advanced server settings and ports.

### 📖 References
- **[AI Tools Reference](AI-Tools-Reference)**: Complete list of available commands.
- **[Custom Tools](Custom-Tools-Development)**: How to write your own tools.
- **[Server Deployment](Server-Setup)**: Hosting the server remotely.

---

## 💙 Community

- **Star on GitHub**: [IvanMurzak/Unity-MCP](https://github.com/IvanMurzak/Unity-MCP)
- **Join Discord**: [Ivan Murzak Dev](https://discord.gg/cfbdMZX99G)
- **Report Issues**: [GitHub Issues](https://github.com/IvanMurzak/Unity-MCP/issues)