# API Reference

Technical reference for Unity-MCP APIs, including the plugin class hierarchy, tool/prompt/resource authoring patterns, transport architecture, and integration details.

## Architecture Overview

Unity-MCP has a three-layer communication architecture:

```
MCP Client (Claude/Cursor/Copilot/etc.)
        |  stdio or streamableHttp
  Unity-MCP-Server  (ASP.NET Core + MCP SDK)
        |  SignalR (deterministic port 50000-59999)
  Unity-MCP-Plugin  (Unity Editor/Runtime)
        |  Unity API (main thread)
      Unity Engine
```

- **Client-to-Server**: stdio (JSON-RPC 2.0 over stdin/stdout) or streamableHttp
- **Server-to-Plugin**: SignalR real-time connection on a deterministic port (SHA256 hash of the project path mapped to 50000-59999)

## Plugin Class Hierarchy

The plugin uses a three-class hierarchy:

```
UnityMcpPlugin (base, partial across 7 files)
├── UnityMcpPluginEditor   — Editor-only singleton; owns the persistent MCP connection
└── UnityMcpPluginRuntime  — Runtime singleton; game-build entry point
```

### UnityMcpPlugin (Base Class)

Namespace: `com.IvanMurzak.Unity.MCP`

The abstract base class provides shared functionality:

```csharp
namespace com.IvanMurzak.Unity.MCP
{
    public partial class UnityMcpPlugin : IDisposable
    {
        public const string Version = "0.51.4";

        // Singleton tracking
        public static bool HasAnyInstance { get; }
        public static bool IsLogEnabled(LogLevel level);
        public static void ApplyLogLevel(LogLevel level);

        // Connection
        public IMcpPlugin? McpPluginInstance { get; }
        public ReadOnlyReactiveProperty<HubConnectionState> ConnectionState { get; }
        public ReadOnlyReactiveProperty<bool> IsConnected { get; }

        // Managers
        public ILogger Logger { get; }
        public Reflector? Reflector { get; }
        public IToolManager? Tools { get; }
        public IPromptManager? Prompts { get; }
        public IResourceManager? Resources { get; }

        // Port/Token generation
        public static string GenerateToken();
        public static int GeneratePortFromDirectory();

        // Connection lifecycle
        public Task<bool> Connect();
        public Task Disconnect();
        public virtual void Dispose();
    }
}
```

### UnityMcpPluginEditor

Editor-only singleton that owns the persistent MCP connection used by Unity Editor tooling:

```csharp
namespace com.IvanMurzak.Unity.MCP
{
    public partial class UnityMcpPluginEditor : UnityMcpPlugin
    {
        public static bool HasInstance { get; }
        public static UnityMcpPluginEditor Instance { get; }

        // Editor-specific
        public void Validate();
        public void Save();
        public static UnityConnectionConfig GetOrCreateConfig(out bool wasCreated);
    }
}
```

### UnityMcpPluginRuntime

Runtime singleton for game builds, separate from the editor connection:

```csharp
namespace com.IvanMurzak.Unity.MCP
{
    public partial class UnityMcpPluginRuntime : UnityMcpPlugin
    {
        public static UnityMcpPluginRuntime Initialize();
    }
}
```

## Attribute-Based Registration

Unity-MCP uses six attributes for registering tools, prompts, and resources. All are discovered at startup via assembly scanning.

### Tool Attributes

| Attribute | Target | Purpose |
|-----------|--------|---------|
| `[McpPluginToolType]` | Class | Marks a class as containing MCP tools |
| `[McpPluginTool]` | Method | Marks a method as a callable MCP tool |

### Prompt Attributes

| Attribute | Target | Purpose |
|-----------|--------|---------|
| `[McpPluginPromptType]` | Class | Marks a class as containing MCP prompts |
| `[McpPluginPrompt]` | Method | Marks a method as an MCP prompt |

### Resource Attributes

| Attribute | Target | Purpose |
|-----------|--------|---------|
| `[McpPluginResourceType]` | Class | Marks a class as containing MCP resources |
| `[McpPluginResource]` | Method | Marks a method as an MCP resource endpoint |

## Tool Development

### Partial Class Pattern

Each tool category is a `partial` class with one operation per file. This keeps files focused and allows the class to share error helpers and constants:

```
Tool_Assets.cs                    — [McpPluginToolType], shared Error class
Tool_Assets.Find.cs               — assets-find tool
Tool_Assets.GetData.cs            — assets-get-data tool
Tool_Assets.Modify.cs             — assets-modify tool
Tool_Assets.Move.cs               — assets-move tool
...
```

### Writing a Tool

```csharp
#nullable enable
using System.ComponentModel;
using com.IvanMurzak.McpPlugin;

namespace com.IvanMurzak.Unity.MCP.Editor.API
{
    [McpPluginToolType]
    public partial class Tool_Example
    {
        [McpPluginTool
        (
            "example-do-something",
            Title = "Example / Do Something",
            ReadOnlyHint = true,
            IdempotentHint = true
        )]
        [Description("Does something useful in the Unity Editor.")]
        public string DoSomething
        (
            [Description("Name of the target object.")]
            string name,

            [Description("Optional limit for results.")]
            int maxResults = 10
        )
        {
            return MainThread.Instance.Run(() =>
            {
                // All Unity API calls MUST run on the main thread
                var go = GameObject.Find(name);
                if (go == null)
                    throw new System.ArgumentException($"GameObject '{name}' not found.");

                return $"Found: {go.name}";
            });
        }
    }
}
```

Key conventions:

- **Namespace**: `com.IvanMurzak.Unity.MCP.Editor.API`
- **`#nullable enable`** at the top of every file
- **Tool ID**: kebab-case with category prefix (e.g., `gameobject-create`, `assets-find`)
- **`[Description]`** on both the method (for the AI) and each parameter
- **`MainThread.Instance.Run()`**: Required wrapper for any Unity API call

### Tool Hints

The `[McpPluginTool]` attribute supports several hint properties:

| Hint | Type | Description |
|------|------|-------------|
| `ReadOnlyHint` | bool | Tool only reads data, does not modify state |
| `IdempotentHint` | bool | Calling repeatedly with same args produces same result |
| `DestructiveHint` | bool | Tool deletes or irreversibly modifies data |
| `OpenWorldHint` | bool | Tool may interact with external systems or trigger domain reloads |

### Return Format

Tools return structured data that gets serialized to JSON. For simple status messages, prefix with `[Success]` or `[Error]`:

```csharp
return "[Success] Created GameObject 'Player' at (0, 0, 0)";
return "[Error] GameObject name cannot be null or empty";
```

For complex returns, tools return typed objects (e.g., `GameObjectRef`, `AssetObjectRef`, `SerializedMember`, `SceneData`) that are automatically serialized.

### Thread Safety

All Unity API calls must execute on the main thread. Use the `MainThread` utility:

```csharp
// Synchronous (blocks until complete)
var result = MainThread.Instance.Run(() =>
{
    return new GameObject("MyObject");
});

// Asynchronous
MainThread.Instance.RunAsync(async () =>
{
    await Task.Yield();
    // Unity operations here
});
```

## Prompt Development

### Writing a Prompt

```csharp
#nullable enable
using System.ComponentModel;
using com.IvanMurzak.McpPlugin;
using com.IvanMurzak.McpPlugin.Common.Model;

namespace com.IvanMurzak.Unity.MCP.Editor.API
{
    [McpPluginPromptType]
    public partial class Prompt_MyCategory
    {
        [McpPluginPrompt(Name = "my-prompt-name", Role = Role.User)]
        [Description("Human-readable description of what this prompt guides the AI to do.")]
        public string MyPrompt()
        {
            return "Instruction text that the AI will receive as a user message.";
        }
    }
}
```

Prompts return a string that becomes the user-role message content. The `[Description]` is shown in the prompt listing for AI clients to browse.

## Resource Development

### Writing a Resource

```csharp
#nullable enable
using com.IvanMurzak.McpPlugin;
using com.IvanMurzak.McpPlugin.Common;
using com.IvanMurzak.McpPlugin.Common.Model;

namespace com.IvanMurzak.Unity.MCP.Editor.API
{
    [McpPluginResourceType]
    public partial class Resource_Example
    {
        [McpPluginResource
        (
            Name = "Example Resource",
            Route = "example://data/{id}",
            MimeType = Consts.MimeType.TextJson,
            ListResources = nameof(ListAll),
            Description = "Get example data by ID."
        )]
        public ResponseResourceContent[] GetById(string uri, string id)
        {
            return MainThread.Instance.Run(() =>
            {
                return ResponseResourceContent.CreateText(
                    uri: uri,
                    mimeType: Consts.MimeType.TextJson,
                    text: "{ \"data\": \"value\" }"
                ).MakeArray();
            });
        }

        public ResponseListResource[] ListAll() => MainThread.Instance.Run(() =>
        {
            return new[]
            {
                new ResponseListResource(
                    uri: "example://data/1",
                    name: "Item 1",
                    enabled: true,
                    mimeType: Consts.MimeType.TextJson)
            };
        });
    }
}
```

The existing resource `gameobject://currentScene/{path}` lists all GameObjects in the active scene and returns serialized component data for a specific GameObject path.

## Object Reference Hierarchy

Unity-MCP uses a hierarchy of reference types to identify Unity objects across the plugin-server boundary:

```
ObjectRef (base — contains InstanceID)
├── AssetObjectRef (+ AssetPath, AssetGuid, AssetType)
│   └── GameObjectRef (+ Path, Name)
├── ComponentRef (+ Index, TypeName)
└── SceneRef (+ Path, BuildIndex)
```

Supporting types include `GameObjectData`, `ComponentData`, `SceneData`, plus `*Shallow` and `*List` variants. All implement `IsValid(out string? error)` for validation.

## Configuration

### Plugin Configuration

The plugin configuration file is stored at:

```
Assets/Resources/AI-Game-Developer-Config.json
```

It stores: host, timeout, transport method, log level, keep-alive setting, and per-feature enable/disable for all tools, prompts, and resources.

### Connection Config

The `UnityConnectionConfig` class holds connection parameters:

- **Host**: Default `localhost`
- **Port**: Deterministic from project path (SHA256 hash mapped to 50000-59999)
- **Token**: Cryptographically random URL-safe token for authentication
- **Transport**: `streamableHttp` (default) or `stdio`

### Server Binary

The MCP Server binary is automatically downloaded from GitHub releases to `Library/mcp-server/{platform}/` (win-x64, osx-x64, linux-x64). The plugin auto-starts it on editor load via `[InitializeOnLoad]`.

## MCP Protocol Messages

Unity-MCP follows the JSON-RPC 2.0 specification over stdio:

**Tool Call Request**:
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "gameobject-create",
    "arguments": {
      "name": "Player",
      "position": {"x": 0, "y": 1, "z": 0},
      "primitiveType": "Cube"
    }
  }
}
```

**Tool Call Response**:
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "content": [
      {
        "type": "text",
        "text": "{\"instanceID\":12345,\"name\":\"Player\",\"path\":\"Player\"}"
      }
    ]
  }
}
```

## Coding Conventions

| Convention | Detail |
|------------|--------|
| Nullable | `#nullable enable` at top of every file |
| Copyright | Box comment header in every file |
| Partial classes | One operation per file (e.g., `Tool_GameObject.Create.cs`) |
| Tool names | kebab-case with category prefix |
| Namespace | `com.IvanMurzak.Unity.MCP.[Tier].[Component]` |
| Thread safety | `MainThread.Instance.Run()` / `RunAsync()` for all Unity API |
| Descriptions | `[System.ComponentModel.Description]` on methods and parameters |

---

For the full list of available tools, prompts, and resources, see the [AI Tools Reference](AI-Tools-Reference).
