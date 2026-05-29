# Server Setup

For most users, **no manual server setup is required**. The Unity plugin automatically downloads, installs, and manages the MCP server binary. This page documents how that process works and covers manual/advanced deployment options.

## Automatic Server Management

The plugin's `McpServerManager` (marked with `[InitializeOnLoad]`) handles the entire server lifecycle automatically when Unity Editor loads:

1. **Download**: On first launch (or after a version update), the server binary is downloaded from [GitHub Releases](https://github.com/IvanMurzak/Unity-MCP/releases) as a platform-specific zip archive.
2. **Install**: The archive is extracted to `Library/mcp-server/<platform>/` inside your Unity project (e.g., `Library/mcp-server/win-x64/unity-mcp-server.exe`). On macOS/Linux, executable permissions (0755) are set automatically.
3. **Version tracking**: A `version` file is written alongside the binary. On subsequent launches, the manager compares this version to the plugin version and re-downloads only when they differ.
4. **Auto-start**: After download completes, the server process is started automatically. The process ID is persisted in `EditorPrefs` to survive domain reloads.
5. **Orphan cleanup**: On startup, the manager kills any orphaned server processes from previous sessions before starting a new one.
6. **Editor quit**: When the Unity Editor quits, the server process is stopped and cleaned up.
7. **CI detection**: In CI environments, server download and auto-start are both skipped.

### Server Status Lifecycle

The server process transitions through these states:

`Stopped` -> `Starting` -> `Running` -> `Stopping` -> `Stopped`

An additional `External` state indicates that an external server process (not managed by the plugin) was detected on the port.

### Port Assignment

The server port is **deterministic** -- it is computed from a SHA256 hash of your Unity project's directory path, mapped to the range **20000 -- 29999** (chosen to avoid Windows ephemeral/reserved ports). This means:

- The same project always gets the same port.
- Different projects get different ports, allowing multiple Unity instances to run simultaneously.
- The port is not a fixed value like 8080.

### Server Binary Location

| Platform | Path |
| :--- | :--- |
| Windows (x64) | `Library/mcp-server/win-x64/unity-mcp-server.exe` |
| Windows (x86) | `Library/mcp-server/win-x86/unity-mcp-server.exe` |
| Windows (ARM64) | `Library/mcp-server/win-arm64/unity-mcp-server.exe` |
| macOS (Intel) | `Library/mcp-server/osx-x64/unity-mcp-server` |
| macOS (Apple Silicon) | `Library/mcp-server/osx-arm64/unity-mcp-server` |
| Linux (x64) | `Library/mcp-server/linux-x64/unity-mcp-server` |
| Linux (ARM64) | `Library/mcp-server/linux-arm64/unity-mcp-server` |

The `Library/` folder is inside your Unity project directory and is excluded from version control by default.

### Launch Arguments

When the plugin starts the server, it passes these arguments:

```
port=<port> plugin-timeout=<timeout> client-transport=streamableHttp authorization=<authOption> [token=<token>]
```

The server is always launched with `client-transport=streamableHttp` regardless of the transport setting in the plugin UI. The client-facing transport (stdio vs. HTTP) is configured separately in each AI agent's MCP config file by the configurators.

## Manual Server Deployment

Manual setup is rarely needed but available for advanced scenarios (remote servers, cloud hosting, custom infrastructure).

### Binary Deployment

Download standalone binaries from the [Releases Page](https://github.com/IvanMurzak/Unity-MCP/releases).

```bash
# STDIO transport (typical for local AI clients)
./unity-mcp-server --port=55000 --client-transport=stdio --plugin-timeout=10000

# HTTP transport (streamableHttp, for remote or web-based clients)
./unity-mcp-server --port=55000 --client-transport=streamableHttp --plugin-timeout=10000
```

### CLI Arguments

| Argument | Default | Description |
| :--- | :--- | :--- |
| `--port` | `8080` | Port for both client and Unity plugin connections. When used with the plugin, this must match the plugin's auto-generated port. |
| `--client-transport` | `streamableHttp` | Transport for the MCP client side: `stdio` or `streamableHttp`. |
| `--plugin-timeout` | `10000` | Timeout in milliseconds for plugin response. |
| `--authorization` | `none` | Authorization mode: `none` or `required`. |
| `--token` | *(none)* | Bearer token (only when authorization is `required`). |

### NuGet Package

The server is published as a NuGet package: [`com.IvanMurzak.Unity.MCP.Server`](https://www.nuget.org/packages/com.IvanMurzak.Unity.MCP.Server)

```bash
dotnet tool install -g com.IvanMurzak.Unity.MCP.Server
```

### Docker Deployment

The official Docker image is available at [`ivanmurzakdev/unity-mcp-server`](https://hub.docker.com/r/ivanmurzakdev/unity-mcp-server).

```bash
# Start with HTTP transport on a specific port
docker run -p 55000:55000 ivanmurzakdev/unity-mcp-server --port=55000 --client-transport=streamableHttp

# Use as a stdio MCP server in a client config
docker run -i --rm ivanmurzakdev/unity-mcp-server --port=55000 --client-transport=stdio
```

For Docker with stdio in an MCP client config:

```json
{
  "mcpServers": {
    "ai-game-developer": {
      "command": "docker",
      "args": ["run", "-i", "--rm", "-p", "55000:55000", "ivanmurzakdev/unity-mcp-server", "--port=55000", "--client-transport=stdio"]
    }
  }
}
```

## Architecture

The MCP Server acts as a bridge between AI clients and the Unity plugin:

```
MCP Client (Claude, Cursor, etc.)
        |  stdio or streamableHttp
  Unity-MCP-Server  (ASP.NET Core, .NET 9.0)
        |  SignalR
  Unity-MCP-Plugin  (Unity Editor)
        |  Unity API (main thread)
      Unity Engine
```

- **Client to Server**: Communication uses stdio (for local CLI clients) or streamableHttp (for HTTP-capable clients).
- **Server to Plugin**: Communication uses SignalR over the auto-generated port.
- The server can run on a remote machine (e.g., in Docker on a cloud VM). The Unity plugin connects to it via SignalR, and AI clients connect via HTTP -- enabling remote AI-driven Unity development.
