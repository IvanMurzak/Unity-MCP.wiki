# Installation Guide

Version **0.76.1** | Minimum Unity **2022.3**

Setting up AI Game Developer (Unity MCP) takes a few minutes. Install the plugin, pick your AI client, and click **Configure**.

> [!IMPORTANT]
> **Path Requirement**: Your Unity project path **must not contain spaces**.
> - OK: `C:/Projects/MyGame`
> - Bad: `C:/My Projects/My Game`

---

## Step 1: Install the Unity Plugin

Choose one of the methods below.

### Option A: Download Installer (Recommended)

1. Download the latest **[AI-Game-Dev-Installer.unitypackage](https://github.com/IvanMurzak/Unity-MCP/releases/latest/download/AI-Game-Dev-Installer.unitypackage)**.
2. Open your Unity project (2022.3 or newer).
3. Double-click the downloaded file, or use `Assets > Import Package > Custom Package`.
4. Click **Import**.

### Option B: OpenUPM CLI

If you have the [OpenUPM CLI](https://github.com/openupm/openupm-cli#installation) installed, run this in your project folder:

```bash
openupm add com.ivanmurzak.unity.mcp
```

### Option C: Git URL (Package Manager)

1. Open Unity Package Manager (`Window > Package Manager`).
2. Click `+` then **Add package from git URL...**
3. Enter:

```
https://github.com/IvanMurzak/Unity-MCP.git?path=/Unity-MCP-Plugin/Assets/root
```

---

## Step 2: Pick an AI Client

You need one MCP-compatible AI client. Choose whichever you prefer:

| Client | Notes |
| :--- | :--- |
| [Claude Code](https://github.com/anthropics/claude-code) | Highly recommended CLI agent |
| [Claude Desktop](https://claude.ai/download) | Native MCP support with latest Claude models |
| [Cursor](https://www.cursor.com/) | AI-native IDE with MCP integration |
| [GitHub Copilot (VS Code)](https://code.visualstudio.com/docs/copilot/overview) | Via the Copilot MCP extension |
| [Antigravity](https://antigravity.google/) | Google's AI agent |
| [Windsurf](https://windsurf.com) | AI-native IDE |
| Any other MCP client | The protocol is universal |

---

## Step 3: Configure

1. Open your Unity project.
2. Go to **Window / AI Game Developer**.
3. Find your AI client in the list and click **Configure**.

That is it. The plugin handles everything else automatically:

- The MCP server binary is **auto-downloaded** to `Library/mcp-server/{platform}/` on first load.
- The server is **auto-started** when Unity opens (via `[InitializeOnLoad]`).
- The connection port is **deterministic** -- it is derived from a SHA256 hash of your project path, mapped to the range 20000--29999. You do not need to choose or remember a port number.

There is no manual server setup required.

> If your AI client is not listed, use the raw JSON shown in the editor window to configure it manually. See the [Configuration](Configuration) page for details.

---

## What Gets Installed

The plugin (`com.ivanmurzak.unity.mcp`) brings the following dependencies automatically:

| Dependency | Version |
| :--- | :--- |
| `com.unity.test-framework` | 1.1.33 |
| `com.unity.modules.uielements` | 1.0.0 |
| `extensions.unity.playerprefsex` | 2.1.5 |
| `org.nuget.microsoft.aspnetcore.signalr.client` | 10.0.3 |
| `org.nuget.microsoft.aspnetcore.signalr.protocols.json` | 10.0.3 |
| `org.nuget.microsoft.codeanalysis.csharp` (Roslyn) | 4.14.0 |
| `org.nuget.r3` | 1.3.0 |
| `org.nuget.system.text.json` | 10.0.3 |

All NuGet-scoped packages are resolved through the OpenUPM registry (`package.openupm.com`).

---

## Troubleshooting

- **"Server not starting"** -- The binary is downloaded asynchronously on first load. Check the Unity console for download progress. Ensure your machine has internet access.
- **AI client says "no tools"** -- Restart the AI client *after* Unity is open and the plugin is connected.
- **Port conflict** -- The deterministic port (20000--29999) is unlikely to conflict, but if it does, you can override it in the AI Game Developer window.
- **Spaces in project path** -- Move your project to a path without spaces.
