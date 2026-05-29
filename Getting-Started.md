# Getting Started

Version **0.76.1** | 71 tools | 46 prompts | 1 resource

This guide walks you from a fresh install to your first AI-driven Unity workflow.

---

## Quick Start

1. **Install the plugin** -- see the [Installation Guide](Installation-Guide) for all methods (installer, OpenUPM, or git URL).
2. **Open the editor window** -- go to **Window / AI Game Developer** in Unity.
3. **Select your AI client** -- click **Configure** next to the client you use.
4. **Start chatting** -- open your AI client and ask it to do something in Unity.

That is the entire setup. The plugin auto-downloads and auto-starts the MCP server binary. No manual server configuration is needed.

---

## Supported AI Clients

The editor window lists 14 built-in configurators. Click **Configure** next to any of them to inject the correct MCP settings automatically.

| # | AI Client | Notes |
| --- | --- | --- |
| 1 | Antigravity | Google's AI agent |
| 2 | Claude Code | Anthropic CLI agent (highly recommended) |
| 3 | Claude Desktop | Anthropic desktop app with native MCP |
| 4 | Codex | OpenAI CLI agent |
| 5 | Cursor | AI-native IDE |
| 6 | Custom | Manual JSON configuration for any MCP client |
| 7 | Gemini | Google Gemini CLI |
| 8 | GitHub Copilot CLI | GitHub's CLI agent |
| 9 | KiloCode | VS Code extension |
| 10 | OpenCode | Terminal-based AI agent |
| 11 | Rider | JetBrains Rider IDE |
| 12 | UnityAi | Unity's built-in AI assistant |
| 13 | VS Code Copilot | GitHub Copilot inside VS Code |
| 14 | VS Copilot | GitHub Copilot inside Visual Studio |

If your client is not listed, use the **Custom** configurator or copy the raw JSON shown in the editor window.

---

## Verify the Connection

After configuration:

1. The **AI Game Developer** window should show a **Connected** status.
2. Open your AI client. It should list the Unity MCP tools (you may see a plug icon or a tools indicator depending on the client).
3. If the status is not connected, check the Unity console for errors and ensure your AI client is running.

### Key details

- **Config file**: `UserSettings/AI-Game-Developer-Config.json` (auto-created).
- **Menu path**: `Window / AI Game Developer`.
- **Port**: Deterministic, derived from SHA256 of your project path, mapped to 20000--29999. You do not need to set it manually.
- **Communication**: The plugin talks to the MCP server over SignalR. The AI client talks to the MCP server over stdio (local) or streamableHttp (remote).

---

## What Can You Do?

The plugin ships with **71 tools**, **46 prompts**, and **1 resource** across these categories:

**Project and Assets** -- find, create, copy, move, delete assets; manage materials, shaders, prefabs; install/remove packages.

**Scene and Hierarchy** -- create, destroy, duplicate, find GameObjects; add/remove/modify components; open, save, create scenes; capture screenshots from Scene View, Game View, or any camera.

**Scripting and Editor** -- read/write/delete C# scripts; compile and execute code dynamically with Roslyn; call any method via reflection; run EditMode/PlayMode tests; read and clear console logs; control play mode.

**Profiling and Diagnostics** -- start/stop the profiler; capture frame timing; read memory, rendering, and script statistics; save and load profiler snapshots.

All tools are available immediately after installation. You can also create your own custom MCP tools, prompts, and resources directly in your project code.

---

## Example Workflow

Here is a simple example using Claude Code (or any other MCP client).

**Goal**: Create a basic scene with a player controller.

1. Open your AI client and type:

   > "Create a new scene called 'Playground'. Add a plane at (0, 0, 0) scaled to (10, 1, 10). Create a capsule named 'Player' at (0, 1, 0). Add a Rigidbody component to the Player. Then create a C# script called 'PlayerController' that moves the Player with WASD keys and attach it to the Player."

2. The AI will use multiple MCP tools to:
   - Create the scene (`scene-create`, `scene-open`)
   - Create the plane and capsule (`gameobject-create`)
   - Add the Rigidbody (`gameobject-component-add`)
   - Write and attach the script (`script-update-or-create`, `gameobject-component-add`)

3. You should see the scene assembled in Unity in real time.

**More things to try:**

- *"Explain my scene hierarchy"* -- the AI reads the current scene and describes it.
- *"Create 3 cubes in a circle with radius 2"* -- procedural placement.
- *"Read the console logs and tell me if there are any errors"* -- debugging.
- *"Run all EditMode tests and report the results"* -- test execution.
- *"Create a metallic golden material and apply it to the Player"* -- asset creation.

---

## Troubleshooting

- **AI says "I don't have tools"** -- Restart the AI client after Unity is open and connected.
- **Connection issues** -- The plugin auto-starts the server. Check the Unity console for errors. Make sure no firewall is blocking the deterministic port.
- **"Server disconnected"** -- This can happen during script compilation or domain reload. The plugin reconnects automatically once compilation finishes.
- **Spaces in project path** -- Move your project to a path without spaces. The plugin validates this on startup.

For more help, see the [Configuration](Configuration) page or join the [Discord server](https://discord.gg/cfbdMZX99G).
