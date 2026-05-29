# Configuration

In most cases, no manual configuration is needed. The Unity plugin auto-configures supported AI clients through built-in **AI Agent Configurators**. Open the dashboard at **Window > AI Game Developer** to see configurator status and trigger setup.

## Plugin Configuration (Unity)

The plugin stores its settings in `UserSettings/AI-Game-Developer-Config.json` (auto-created on first launch). Open the configuration dashboard via the Unity menu:

**Window > AI Game Developer**

### Config File Structure

The `AI-Game-Developer-Config.json` file contains the following settings:

| Setting | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `host` | string | `http://localhost:<port>` | Server URL. Port is auto-generated (see below). |
| `keepConnected` | bool | `true` | Whether the plugin should maintain a persistent connection. Defaults to `false` in CI environments. |
| `keepServerRunning` | bool | `true` | Whether the server process should stay running across sessions. Defaults to `false` in CI environments. |
| `generateSkillFiles` | bool | `false` | Whether to generate skill files for the AI agent. |
| `transportMethod` | string | `streamableHttp` | Transport method: `streamableHttp` or `stdio`. |
| `authOption` | string | `none` | Authorization mode: `none` or `required`. |
| `logLevel` | string | `Warning` | Log verbosity: `Trace`, `Debug`, `Information`, `Warning`, `Error`, `Critical`. |
| `timeoutMs` | int | `10000` | Timeout in milliseconds for plugin-to-server communication. |
| `token` | string | *(auto-generated)* | Cryptographically random URL-safe token for authorization. |
| `tools` | array | `[]` | Per-tool enable/disable list (name + enabled flag). |
| `prompts` | array | `[]` | Per-prompt enable/disable list. |
| `resources` | array | `[]` | Per-resource enable/disable list. |

### Port Generation

The port is **not** a fixed value like 8080. It is deterministically generated from your Unity project's directory path:

- Algorithm: SHA256 hash of the lowercase project directory path
- Port range: **20000 -- 29999** (chosen to avoid Windows ephemeral/reserved ports)
- The same project path always produces the same port, so multiple Unity projects can run simultaneously without port conflicts.

## AI Agent Configurators

The plugin includes **15 configurators** that auto-generate MCP configuration files for supported AI clients. Each configurator supports both **stdio** and **HTTP (streamableHttp)** transport modes and handles platform-specific config file paths (Windows vs. macOS/Linux).

To use a configurator, open **Window > AI Game Developer**, select the AI agent tab, and click the configure button. The plugin writes the appropriate config file automatically.

| Configurator | Config File Location | Description |
| :--- | :--- | :--- |
| **Antigravity** | `~/.gemini/antigravity/mcp_config.json` | Google Antigravity AI agent. |
| **Claude Code** | `.mcp.json` (project root) | Anthropic Claude Code CLI. Recommended over Claude Desktop. |
| **Claude Desktop** | `%APPDATA%/Claude/claude_desktop_config.json` (Win) or `~/Library/Application Support/Claude/claude_desktop_config.json` (Mac) | Claude Desktop app. STDIO only -- does not support HTTP transport. |
| **Cline** | `<VS Code globalStorage>/saoudrizwan.claude-dev/settings/cline_mcp_settings.json` | Cline VS Code extension. |
| **Codex** | `.codex/config.toml` (project root) | OpenAI Codex CLI. Uses TOML config format. |
| **Cursor** | `.cursor/mcp.json` (project root) | Cursor AI-powered code editor. |
| **Custom** | N/A | Generic configurator for any MCP-compatible client. Displays raw JSON/Docker commands for manual copy-paste. |
| **Gemini** | `.gemini/settings.json` (project root) | Google Gemini CLI. |
| **GitHub Copilot CLI** | `~/.copilot/mcp-config.json` | GitHub Copilot terminal agent. |
| **Kilo Code** | `.kilocode/mcp.json` (project root) | Kilo Code AI agent. |
| **OpenCode** | `opencode.json` (project root) | OpenCode CLI. Uses `command` as a JSON array (not a string path). |
| **Rider (Junie)** | `.junie/mcp/mcp.json` (project root) | JetBrains Rider with Junie AI. STDIO recommended -- HTTP has stability issues. |
| **Unity AI** | `UserSettings/mcp.json` (project root) | Unity's built-in AI integration. Configure via Edit > Project Settings > AI > MCP Servers. |
| **VS Code (Copilot)** | `.vscode/mcp.json` (project root) | Visual Studio Code with GitHub Copilot extension. |
| **Visual Studio (Copilot)** | `.vs/mcp.json` (project root) | Visual Studio with GitHub Copilot. |

## Manual Client Configuration (JSON)

If you prefer to configure your AI client manually, add an MCP server entry pointing to the server binary. The port must match the value shown in the Unity dashboard.

### STDIO Transport

```json
{
  "mcpServers": {
    "ai-game-developer": {
      "command": "<project>/Library/mcp-server/<platform>/unity-mcp-server",
      "args": [
        "port=<port>",
        "plugin-timeout=10000",
        "client-transport=stdio"
      ]
    }
  }
}
```

### HTTP Transport (streamableHttp)

```json
{
  "mcpServers": {
    "ai-game-developer": {
      "type": "http",
      "url": "http://localhost:<port>"
    }
  }
}
```

Replace `<project>` with your Unity project path, `<platform>` with your platform identifier (e.g., `win-x64`, `osx-arm64`, `linux-x64`), and `<port>` with the port shown in the Unity dashboard.

> **Note**: The paths above point to `Library/mcp-server/...` because the plugin automatically downloads the server binary there. If you downloaded the server binary manually, point `command` to that location instead.

## Server CLI Arguments

The `unity-mcp-server` executable accepts the following arguments:

| Argument | Default | Description |
| :--- | :--- | :--- |
| `--port` | *(project-specific)* | Port for both client and plugin connections. |
| `--client-transport` | `streamableHttp` | Transport for MCP client communication: `stdio` or `streamableHttp`. |
| `--plugin-timeout` | `10000` | Timeout in milliseconds for plugin response. |
| `--authorization` | `none` | Authorization mode: `none` or `required`. |
| `--token` | *(none)* | Bearer token for authorization (only used when authorization is `required`). |

## Docker Usage

For HTTP transport or remote setups, you can run the server via Docker:

```bash
docker run -p <port>:<port> ivanmurzakdev/unity-mcp-server --port=<port> --client-transport=streamableHttp
```

Or configure your client to use Docker with stdio:

```json
{
  "mcpServers": {
    "ai-game-developer": {
      "command": "docker",
      "args": ["run", "-i", "--rm", "-p", "<port>:<port>", "ivanmurzakdev/unity-mcp-server", "--port=<port>", "--client-transport=stdio"]
    }
  }
}
```
