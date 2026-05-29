# Frequently Asked Questions

## General

### What is Unity-MCP?

Unity-MCP bridges AI assistants (Claude, Cursor, Copilot, Gemini, etc.) with Unity Editor and Runtime via the [Model Context Protocol](https://modelcontextprotocol.io/). It lets AI clients create GameObjects, manage assets, write scripts, take screenshots, run tests, and more -- directly inside Unity.

### Is Unity-MCP free?

Yes. It is open source under the Apache 2.0 License.

### Which AI clients are supported?

Unity-MCP includes built-in configurators for 14 AI clients, plus a **Custom** option for any other MCP client:

Antigravity, Claude Code, Claude Desktop, Cline, Codex, Cursor, Gemini, GitHub Copilot CLI, KiloCode, OpenCode, Rider, UnityAi, VS Code Copilot, and VS Copilot.

### What Unity versions are supported?

Unity **2022.3** and newer.

## Architecture

### How does communication work?

```
AI Client (Claude/Cursor/etc.)
    | stdio or streamableHttp
MCP Server (ASP.NET Core)
    | SignalR
Unity Plugin (Editor/Runtime)
    | Unity API (main thread)
Unity Engine
```

The MCP Server bridges the AI client and the Unity plugin. The AI client connects to the server via **stdio** or **streamableHttp**. The plugin connects to the server via **SignalR**.

### How does the server start?

The plugin auto-downloads the server binary from GitHub Releases to `Library/mcp-server/{platform}/` (one binary per OS and CPU architecture, e.g. `win-x64`, `osx-arm64`, `linux-x64`). On Unity Editor load, the plugin automatically starts the server. No manual setup is required.

### What port does it use?

The port is **deterministic**: a SHA256 hash of the Unity project directory path, mapped to the range **20000-29999**. The same project always uses the same port. You do not configure the port manually.

### What are the plugin classes?

- `UnityMcpPlugin` -- abstract base class with shared logic (version, logging, token generation, port calculation)
- `UnityMcpPluginEditor` -- Editor-only singleton that manages the editor MCP connection
- `UnityMcpPluginRuntime` -- Runtime singleton for game builds

Namespace: `com.IvanMurzak.Unity.MCP`

## Capabilities

### How many tools, prompts, and resources are available?

- **71 tools** across 13 categories
- **46 prompts** across 6 categories
- **1 resource** (GameObject hierarchy from current scene)

### What tool categories are available?

| Category | Count | Examples |
|----------|-------|---------|
| Assets | 17 | `assets-find`, `assets-modify`, `assets-delete`, `assets-copy`, `assets-move`, `assets-prefab-create`, `assets-material-create`, `assets-shader-get-data` |
| Profiler | 12 | `profiler-start`, `profiler-stop`, `profiler-get-status`, `profiler-get-memory-stats`, `profiler-capture-frame` |
| GameObject | 11 | `gameobject-create`, `gameobject-find`, `gameobject-modify`, `gameobject-destroy`, `gameobject-component-add` |
| Scene | 7 | `scene-create`, `scene-open`, `scene-save`, `scene-list-opened`, `scene-unload` |
| Editor | 4 | `editor-application-get-state`, `editor-application-set-state`, `editor-selection-get`, `editor-selection-set` |
| Script | 4 | `script-read`, `script-update-or-create`, `script-delete`, `script-execute` |
| Package | 4 | `package-add`, `package-remove`, `package-list`, `package-search` |
| Screenshot | 4 | `screenshot-camera`, `screenshot-game-view`, `screenshot-scene-view`, `screenshot-isolated` |
| Object | 2 | `object-get-data`, `object-modify` |
| Reflection | 2 | `reflection-method-find`, `reflection-method-call` |
| Console | 2 | `console-get-logs`, `console-clear-logs` |
| Tests | 1 | `tests-run` |
| Type | 1 | `type-get-json-schema` |

### What prompt categories are available?

| Category | Count | Examples |
|----------|-------|---------|
| Scripting & Code | 8 | `generate-monobehaviour-template`, `create-singleton-manager`, `implement-object-pooling`, `add-state-machine` |
| GameObject & Component | 8 | `add-standard-components`, `setup-player-controller`, `create-ui-canvas`, `add-physics-interactions` |
| Scene Management | 6 | `setup-basic-scene`, `organize-scene-hierarchy`, `add-lighting-setup`, `create-environment-template` |
| Debugging & Testing | 8 | `add-debug-visualization`, `setup-performance-profiling`, `create-unit-tests`, `create-automated-tests` |
| Asset Management | 8 | `organize-project-structure`, `create-material-library`, `setup-addressables`, `optimize-texture-settings` |
| Animation & Timeline | 8 | `setup-animator-controller`, `create-simple-tweening`, `setup-timeline-sequence`, `create-procedural-animation` |

## Setup & Configuration

### Where is the configuration file?

`UserSettings/AI-Game-Developer-Config.json` -- auto-created by the plugin. It stores host, timeout, transport, log level, and per-feature enable/disable for all tools, prompts, and resources.

### Where is the plugin UI?

`Window > AI Game Developer` in the Unity menu bar.

### Can I add custom tools?

Yes. Create a class with `[AiToolType]` and add methods with `[AiTool]`. Wrap Unity API calls in `MainThread.Instance.Run()`. See the [Custom Tools Development](Custom-Tools-Development) guide for details.

### Can I disable specific tools or prompts?

Yes. Open `Window > AI Game Developer` and use the Tools, Prompts, or Resources tabs to enable or disable individual features. Settings are saved in the config file.

## Troubleshooting

### The AI client says it has no Unity tools

1. Check the connection status in `Window > AI Game Developer`
2. Verify the AI client configuration was generated (click the configure button for your client)
3. Restart the AI client after configuration changes

### Tools return errors

Tool results are prefixed with `[Success]` or `[Error]`. Check the Unity Console for detailed error messages. Common causes: referenced GameObject does not exist, asset path is incorrect, or the scene is not loaded.

### Where can I get help?

- [GitHub Issues](https://github.com/IvanMurzak/Unity-MCP/issues) for bug reports
- [GitHub Discussions](https://github.com/IvanMurzak/Unity-MCP/discussions) for questions
- [Troubleshooting guide](Troubleshooting) for step-by-step solutions
