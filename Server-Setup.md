# Server Deployment

For most users, the local server managed by the Unity Plugin (which launches it automatically or via configuration) is sufficient.
However, for cloud environments or advanced setups, you can deploy the Unity-MCP Server manually.

## Docker Deployment

The official Docker image is available at `ivanmurzakdev/unity-mcp-server`.

### Basic Usage (HTTP)
Exposes the server on port 8080.
```bash
docker run -p 8080:8080 ivanmurzakdev/unity-mcp-server
```

### With Environment Variables
```bash
docker run \
  -e UNITY_MCP_PORT=9000 \
  -e UNITY_MCP_CLIENT_TRANSPORT=http \
  -p 9000:9000 \
  ivanmurzakdev/unity-mcp-server
```

## Binary Deployment

You can download standalone binaries from the [Releases Page](https://github.com/IvanMurzak/Unity-MCP/releases).

### Command Line Arguments
```bash
./unity-mcp-server --port 8080 --client-transport stdio
```

See [Configuration](Configuration) for a full list of arguments.

## Architecture Notes

The Server acts as a hub.
- **Client (AI)** connects to Server (via stdio/http).
- **Plugin (Unity)** connects to Server (via TCP/WebSockets).

This means the Server can run on a cloud machine (e.g., AWS/GCP) inside Docker, and your local Unity Editor can connect to it (via Tunneling or direct IP), enabling a remote AI agent to control your local Editor.