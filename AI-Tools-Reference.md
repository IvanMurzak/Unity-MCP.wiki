# AI Tools Reference

The agent can do virtually anything you can do in the Unity Editor through a small set of compact tools. Most Editor work goes through **RQL**, a query language over the Editor's data: one query answers what used to take many tool calls, so the agent needs fewer calls and tokens and works faster and cheaper. RQL was compared with one-tool-per-action reflection tools in [agent-in-the-loop evaluations](https://github.com/IvanMurzak/RQL/blob/main/RESULTS.md#33-rql-vs-conventional-reflection-tools) that measure tokens and tool calls. The one-tool-per-action tools of versions before 1.0.0 (`gameobject-create`, `scene-save`, `console-get-logs`, …) were replaced by RQL in [#1017](https://github.com/IvanMurzak/Unity-MCP/pull/1017); the [table at the end](#tools-removed-in-100) maps them.

<img src="images/rql-loop.svg" alt="The agent discovers with rql-schema, reads with rql-query, changes with rql-mutate, then verifies with screenshots or tests" width="100%">

**Shown** tools are listed to the agent after installation. **Hidden** tools are installed and run when called by name; show them with `tool-set-visibility`, in the AI Game Dev window, or with `unity-mcp-cli configure <path> --enable-tools <ids>`. List everything with `unity-tool-list` or `unity-mcp-cli tools`.

## RQL

All three are shown by default.

- `rql-query` reads Editor data, e.g. `roots | recurse children | select name active`
- `rql-mutate` changes data or calls Editor operations, e.g. `editor | call CreateGameObject({name: "Ground", primitive: "Plane"})`
- `rql-schema` describes sources, types, members and calls; `rql-schema "guide:<topic>"` prints a guide

**Sources:** `scenes`, `roots`, `objects` (every GameObject in the loaded scenes), `selection`, `prefab` (open in prefab mode), `editor` (create GameObjects, materials, folders and scenes; open and save scenes and prefabs; copy, move and delete assets; execute menu items), `settings`, `console`, `shaders`, `componentTypes`, `tests`, `testResults`, `profiler`, `lighting`, `assetStore`. Assets by path: `unity.asset("Assets/…")`.

## Screenshots

| ID | Default | What it does |
| --- | --- | --- |
| `screenshot-isolated` | shown | Render one GameObject alone from a chosen angle |
| `screenshot-scene-view` | hidden | Capture the Scene View |
| `screenshot-game-view` | hidden | Capture the Game View |
| `screenshot-camera` | hidden | Capture a camera's view |

All four take an optional `savePath` to also write the PNG inside the project (never over an existing file; under `Assets/` it is imported as an asset).

## Scripting and tests

| ID | Default | What it does |
| --- | --- | --- |
| `script-execute` | shown | Compile and run C# with Roslyn |
| `tests-run` | shown | Run EditMode/PlayMode tests selected with RQL over the `tests` source |
| `script-read` | hidden | Read a script file |
| `script-update-or-create` | hidden | Write a script file |
| `script-delete` | hidden | Delete script files |

## Packages and Asset Store

| ID | Default | What it does |
| --- | --- | --- |
| `package-list` | shown | Installed packages |
| `package-search` | shown | Search the registry and installed packages |
| `package-add` | shown | Install from the registry, a Git URL or a local path |
| `package-remove` | shown | Uninstall a package |
| `assetstore-library` | shown | Asset Store packages you own or have downloaded |
| `assetstore-add` | shown | Import a downloaded package without the import dialog |

## Tool management

| ID | Default | What it does |
| --- | --- | --- |
| `unity-tool-list` | shown | Every tool and whether the agent sees it |
| `tool-set-visibility` | hidden | Show or hide tools |
| `tool-set-enabled-state` | hidden | Deprecated alias of `tool-set-visibility` |

## Profiling and lighting

No separate tools: use `rql-query` / `rql-mutate` on the sources.

- `profiler`: memory, rendering, script and frame snapshots; calls `Start`, `Stop`, `ClearFrames`, `EnableModule`, `Save`, `Load`.
- `lighting`: environment (ambient, fog, skybox, sun, reflections), Lighting Settings and baking; calls `CreateSettings`, `UseSettings`, `Bake`, `CancelBake`, `ClearBakedData`, `BakeReflectionProbes`. `LightProbeGroup` has `PlaceGrid(size, spacing)`, `ReflectionProbe` has `Bake()`.

## Prompts, resources, extensions

- **Prompts:** built-in prompts for scenes, GameObject and components, assets, scripting, debugging and testing, animation and timeline. All are hidden by default; show them with `unity-mcp-cli configure <path> --enable-all-prompts` or in the window.
- **Resources:** none built in; you can [add your own](Custom-Tools-Development#resources).
- **Extensions** add more tools (Animation, Cinemachine, ProBuilder, Terrain, Tilemap, …): see [Installation Guide](Installation-Guide#extensions).

## Tools removed in 1.0.0

| Old ID | Now |
| --- | --- |
| `scene-list-opened`, `scene-get-data` | `rql-query`: `scenes`, `roots`, `objects` |
| `scene-create`, `scene-open`, `scene-save` | `editor \| call NewScene(…)`, `OpenScene(…)`, `SaveScenes()` |
| `gameobject-create` | `editor \| call CreateGameObject({name, primitive, position, rotation, scale})` |
| `gameobject-find` | `objects \| where name == "…" \| select path name active` |
| `gameobject-duplicate`, `gameobject-destroy` | `objects \| where name == "…" \| call Duplicate()` / `call Destroy()` |
| `gameobject-modify`, `object-modify` | `… \| set <member> = <value>` |
| `gameobject-component-add` | `… \| call AddComponent("Rigidbody")` |
| `gameobject-component-list-all` | `componentTypes` |
| `assets-find`, `assets-get-data`, `assets-modify` | `unity.assets("t:Material")`; `unity.asset("Assets/…") \| select …` / `set …` |
| `assets-material-create` | `editor \| call CreateMaterial("Assets/….mat")` |
| `assets-prefab-*` | `… \| call SaveAsPrefab(…)`; `editor \| call OpenPrefab(…)`, `SavePrefab()`, `ClosePrefab()`, `InstantiatePrefab(…)` |
| `console-get-logs`, `console-clear-logs` | `console`; `editor \| call ClearConsole()` |
| `editor-application-get-state`, `-set-state` | `editor \| select isPlaying isPaused isCompiling`; `editor \| set isPlaying = true` |
| `editor-selection-get`, `-set` | `selection`; `editor \| set selection = [ref(…)]` |

Exact signatures: `rql-schema`. Full list: [docs/default-mcp-tools.md](https://github.com/IvanMurzak/Unity-MCP/blob/main/docs/default-mcp-tools.md).
