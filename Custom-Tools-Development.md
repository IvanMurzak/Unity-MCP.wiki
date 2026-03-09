# Custom Tools Development

Unity-MCP uses an attribute-based system to register MCP tools, prompts, and resources. You can extend the plugin by adding your own implementations that AI clients will discover automatically.

## Tools

### Attribute Overview

| Attribute | Target | Purpose |
|-----------|--------|---------|
| `[McpPluginToolType]` | Class | Marks a class as containing MCP tools |
| `[McpPluginTool]` | Method | Marks a method as a callable MCP tool |
| `[Description]` | Class or method or parameter | Provides AI-readable documentation |

### Partial Class Pattern

Built-in tools use `partial` classes with one operation per file. For example, `Tool_GameObject` is declared once with `[McpPluginToolType]` in `GameObject.cs`, and each operation lives in its own file (`GameObject.Create.cs`, `GameObject.Find.cs`, etc.). This keeps files focused and easy to navigate.

**Base class file** (`GameObject.cs`):

```csharp
#nullable enable
using com.IvanMurzak.McpPlugin;

namespace com.IvanMurzak.Unity.MCP.Editor.API
{
    [McpPluginToolType]
    public partial class Tool_GameObject
    {
        // Shared helpers, error messages, constants
    }
}
```

**Operation file** (`GameObject.Create.cs`):

```csharp
#nullable enable
using System;
using System.ComponentModel;
using com.IvanMurzak.McpPlugin;
using UnityEditor;
using UnityEngine;

namespace com.IvanMurzak.Unity.MCP.Editor.API
{
    public partial class Tool_GameObject
    {
        [McpPluginTool
        (
            "gameobject-create",
            Title = "GameObject / Create"
        )]
        [Description("Create a new GameObject in opened Prefab or in a Scene.")]
        public GameObjectRef Create
        (
            [Description("Name of the new GameObject.")]
            string name,
            [Description("Parent GameObject reference.")]
            GameObjectRef? parentGameObjectRef = null,
            [Description("Transform position of the GameObject.")]
            Vector3? position = null,
            [Description("Transform rotation of the GameObject. Euler angles in degrees.")]
            Vector3? rotation = null,
            [Description("Transform scale of the GameObject.")]
            Vector3? scale = null,
            [Description("World or Local space of transform.")]
            bool isLocalSpace = false,
            PrimitiveType? primitiveType = null
        )
        {
            if (string.IsNullOrEmpty(name))
                throw new ArgumentException("Name cannot be null or empty.", nameof(name));

            return MainThread.Instance.Run(() =>
            {
                var go = primitiveType != null
                    ? GameObject.CreatePrimitive(primitiveType.Value)
                    : new GameObject(name);

                go.name = name;

                // Set parent, transform, mark dirty, repaint...
                EditorUtility.SetDirty(go);
                return new GameObjectRef(go);
            });
        }
    }
}
```

### Another Example: Read-Only Tool with Hints

The `[McpPluginTool]` attribute supports optional hints such as `ReadOnlyHint` and `IdempotentHint`:

```csharp
#nullable enable
using System.Collections.Generic;
using System.ComponentModel;
using com.IvanMurzak.McpPlugin;
using UnityEditor;

namespace com.IvanMurzak.Unity.MCP.Editor.API
{
    public partial class Tool_Assets
    {
        [McpPluginTool
        (
            "assets-find",
            Title = "Assets / Find",
            ReadOnlyHint = true,
            IdempotentHint = true
        )]
        [Description("Search the asset database using the search filter string.")]
        public List<AssetObjectRef> Find
        (
            [Description("The filter string can contain search data for names, labels (l:), types (t:), etc.")]
            string? filter = null,
            [Description("The folders where the search will start.")]
            string[]? searchInFolders = null,
            [Description("Maximum number of assets to return.")]
            int maxResults = 10
        )
        {
            if (maxResults <= 0)
                throw new System.ArgumentException($"{nameof(maxResults)} must be greater than zero.");

            return MainThread.Instance.Run(() =>
            {
                var assetGuids = (searchInFolders?.Length ?? 0) == 0
                    ? AssetDatabase.FindAssets(filter ?? string.Empty)
                    : AssetDatabase.FindAssets(filter ?? string.Empty, searchInFolders);

                var response = new List<AssetObjectRef>();
                for (var i = 0; i < assetGuids.Length && i < maxResults; i++)
                {
                    var assetPath = AssetDatabase.GUIDToAssetPath(assetGuids[i]);
                    var assetType = AssetDatabase.GetMainAssetTypeAtPath(assetPath);
                    var assetObject = AssetDatabase.LoadAssetAtPath(assetPath, assetType);
                    if (assetObject == null) continue;
                    response.Add(new AssetObjectRef(assetObject));
                }
                return response;
            });
        }
    }
}
```

### Key Rules for Tools

1. **Naming**: Use kebab-case with a category prefix (e.g., `gameobject-create`, `assets-find`, `scene-open`).
2. **Thread safety**: Wrap all Unity API calls in `MainThread.Instance.Run(() => ...)` (synchronous) or `MainThread.Instance.RunAsync()` (asynchronous). Unity APIs are not thread-safe.
3. **Nullable**: Add `#nullable enable` at the top of every file. Use nullable parameters (`string? filter = null`) for optional AI inputs.
4. **Copyright header**: Every file must include the standard copyright box comment.
5. **Descriptions**: Use `[Description]` on both the method and each parameter so the AI understands what the tool does and what inputs it expects.

### Writing a Custom Tool from Scratch

```csharp
/*
------------------------------------------------------------------
  Copyright header (see existing files for the full box format)
------------------------------------------------------------------
*/

#nullable enable
using System.ComponentModel;
using com.IvanMurzak.McpPlugin;
using com.IvanMurzak.Unity.MCP.Runtime.Utils;
using UnityEngine;

namespace com.IvanMurzak.Unity.MCP.Editor.API
{
    [McpPluginToolType]
    public partial class Tool_MyCustom
    {
        [McpPluginTool("mycustom-greet", Title = "MyCustom / Greet")]
        [Description("Returns a greeting message for the given name.")]
        public string Greet
        (
            [Description("The name to greet.")]
            string name
        )
        {
            if (string.IsNullOrEmpty(name))
                throw new System.ArgumentException("Name cannot be null or empty.", nameof(name));

            // No Unity API calls here, so MainThread is not required.
            return $"[Success] Hello, {name}!";
        }
    }
}
```

If your tool touches any Unity API (GameObjects, AssetDatabase, EditorUtility, etc.), wrap the call:

```csharp
return MainThread.Instance.Run(() =>
{
    // Safe to call Unity APIs here
    var go = new GameObject("Example");
    return $"[Success] Created {go.name}";
});
```

### Return Format

Tool methods can return `string`, typed objects (like `GameObjectRef`, `List<AssetObjectRef>`), or `Task<string>` for async operations. When returning plain strings, prefix with `[Success]` or `[Error]` to give the AI structured feedback:

- `[Success] Created 'Player' at (0, 0, 0)`
- `[Error] GameObject name cannot be null or empty`

When returning typed objects (as the built-in tools do), the framework serializes them automatically.

### Supported Parameter Types

- Primitives: `int`, `float`, `bool`, `string`
- Unity types: `Vector2`, `Vector3`, `Quaternion`, `Color`, `PrimitiveType`
- Nullable wrappers: `Vector3?`, `int?`, `bool?` for optional parameters
- Arrays: `string[]`, `int[]`
- Enums: any `enum` type
- Custom reference types: `GameObjectRef`, `ComponentRef`, etc.

Use `[Description]` on every parameter to help the AI understand what to pass.

---

## Prompts

Prompts provide pre-written instructions that an AI client can use as starting points. They are registered with `[McpPluginPromptType]` and `[McpPluginPrompt]`.

### Attribute Overview

| Attribute | Target | Purpose |
|-----------|--------|---------|
| `[McpPluginPromptType]` | Class | Marks a class as containing MCP prompts |
| `[McpPluginPrompt]` | Method | Marks a method as an MCP prompt |

### Example: Prompt Class

Based on the built-in `Prompt_GameObjectComponent`:

```csharp
#nullable enable
using System.ComponentModel;
using com.IvanMurzak.McpPlugin;
using com.IvanMurzak.McpPlugin.Common.Model;

namespace com.IvanMurzak.Unity.MCP.Editor.API
{
    [McpPluginPromptType]
    public partial class Prompt_GameObjectComponent
    {
        [McpPluginPrompt(Name = "add-standard-components", Role = Role.User)]
        [Description("Add common Unity components like Rigidbody, Collider, and Renderer to selected GameObjects.")]
        public string AddStandardComponents()
        {
            return "Add standard Unity components to selected GameObjects: "
                 + "MeshRenderer, MeshFilter, Collider, and Rigidbody as appropriate for the object type.";
        }

        [McpPluginPrompt(Name = "setup-player-controller", Role = Role.User)]
        [Description("Create a basic player controller with movement scripts and necessary components.")]
        public string SetupPlayerController()
        {
            return "Create player GameObject with CharacterController or Rigidbody, "
                 + "add basic movement script with WASD controls, camera follow, and jump mechanics.";
        }
    }
}
```

### Key Rules for Prompts

1. **Naming**: Use kebab-case (e.g., `add-standard-components`, `setup-player-controller`).
2. **Role**: Set `Role = Role.User` to indicate the prompt is from the user's perspective.
3. **Return value**: Return a plain `string` containing the prompt text the AI will receive.
4. **Description**: Use `[Description]` so the AI client can display what the prompt does before the user selects it.
5. Prompts do not typically need `MainThread.Instance.Run()` since they return static text, not Unity API results.

---

## Resources

Resources expose read-only data that AI clients can subscribe to or query. They are registered with `[McpPluginResourceType]` and `[McpPluginResource]`.

### Attribute Overview

| Attribute | Target | Purpose |
|-----------|--------|---------|
| `[McpPluginResourceType]` | Class | Marks a class as containing MCP resources |
| `[McpPluginResource]` | Method | Marks a method as an MCP resource |

### Example: Resource Class

Based on the built-in `Resource_GameObject`:

```csharp
#nullable enable
using System;
using System.Linq;
using com.IvanMurzak.McpPlugin;
using com.IvanMurzak.McpPlugin.Common;
using com.IvanMurzak.McpPlugin.Common.Model;
using com.IvanMurzak.Unity.MCP.Runtime.Utils;
using UnityEditor.SceneManagement;
using UnityEngine;

namespace com.IvanMurzak.Unity.MCP.Editor.API
{
    using Consts = McpPlugin.Common.Consts;

    [McpPluginResourceType]
    public partial class Resource_GameObject
    {
        [McpPluginResource
        (
            Name = "GameObject from Current Scene by Path",
            Route = "gameobject://currentScene/{path}",
            MimeType = Consts.MimeType.TextJson,
            ListResources = nameof(CurrentSceneAll),
            Description = "Get gameObject's components and the values of each explicit property."
        )]
        public ResponseResourceContent[] CurrentScene(string uri, string path)
        {
            if (string.IsNullOrEmpty(path))
                throw new Exception("Path to the GameObject is empty.");

            return MainThread.Instance.Run(() =>
            {
                var go = GameObjectUtils.FindByPath(path)
                    ?? throw new Exception($"GameObject by path '{path}' not found.");

                // Serialize and return as JSON
                return ResponseResourceContent.CreateText(
                    uri: uri,
                    mimeType: Consts.MimeType.TextJson,
                    text: /* serialized GameObject data */
                ).MakeArray();
            });
        }

        // Called by MCP to list all available resources of this type
        public ResponseListResource[] CurrentSceneAll() => MainThread.Instance.Run(() =>
        {
            return EditorSceneManager.GetActiveScene().GetRootGameObjects()
                .SelectMany(root => GameObjectUtils.GetAllRecursively(root))
                .Select(kvp => new ResponseListResource(
                    uri: $"gameobject://currentScene/{kvp.Key}",
                    name: kvp.Value.name,
                    enabled: true,
                    mimeType: Consts.MimeType.TextJson))
                .ToArray();
        });
    }
}
```

### Key Rules for Resources

1. **Route**: Define a URI template with parameters in braces (e.g., `gameobject://currentScene/{path}`).
2. **ListResources**: Point to a method that returns `ResponseListResource[]` so the AI client can enumerate available resources.
3. **MimeType**: Specify the MIME type of the returned content (e.g., `Consts.MimeType.TextJson`).
4. **Thread safety**: Use `MainThread.Instance.Run()` when accessing Unity APIs, just like tools.
5. **Return type**: Return `ResponseResourceContent[]` from the resource method.

---

## Discovery and Registration

When the Unity Plugin starts (or after a script recompilation), it scans all loaded assemblies for classes decorated with `[McpPluginToolType]`, `[McpPluginPromptType]`, and `[McpPluginResourceType]`. Valid methods within those classes are automatically registered. The AI client sees them immediately in its tool/prompt/resource list.

No manual registration is needed. Just add the attributes and the framework handles the rest.

## Namespace Reference

All built-in API classes live under `com.IvanMurzak.Unity.MCP.Editor.API`. The attribute types come from:

- `com.IvanMurzak.McpPlugin` -- `[McpPluginToolType]`, `[McpPluginTool]`, `[McpPluginPromptType]`, `[McpPluginPrompt]`, `[McpPluginResourceType]`, `[McpPluginResource]`
- `com.IvanMurzak.McpPlugin.Common.Model` -- `Role`, `ResponseResourceContent`, `ResponseListResource`
- `System.ComponentModel` -- `[Description]`
