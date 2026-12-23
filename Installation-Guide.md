# Installation Guide

| Requirement | Value |
| --- | --- |
| Unity | 2022.3 or newer (CI tests 2022.3 and Unity 6 versions) |
| OS | Windows, macOS and Linux (tested and supported) |
| Project path | No spaces anywhere in the path |
| `unity-mcp-cli` (optional) | Node.js 22.14 or newer |
| AI agent | Any MCP client: Claude Code, Codex, Cursor, GitHub Copilot, Gemini, … |

The package is `com.ivanmurzak.unity.mcp` on [OpenUPM](https://openupm.com/packages/com.ivanmurzak.unity.mcp/). Its dependencies resolve through the OpenUPM scoped registry, which every method below sets up for you.

## Option 1: Installer

1. Download [AI-Game-Dev-Installer.unitypackage](https://github.com/IvanMurzak/Unity-MCP/releases/latest/download/AI-Game-Dev-Installer.unitypackage).
2. Import it: double-click the file with the project open, or `Assets > Import Package > Custom Package`.
3. Wait for the Package Manager to resolve, then open **Window > AI Game Dev**.

## Option 2: `unity-mcp-cli`

Edits `Packages/manifest.json` directly, so the Editor does not need to be open. Without `--plugin-version` it never downgrades an installed version.

```bash
npm install -g unity-mcp-cli            # or prefix any command with npx
unity-mcp-cli install-plugin ./MyGame   # path defaults to the current folder
unity-mcp-cli install-plugin ./MyGame --plugin-version <version>
```

The CLI can also set up the rest of the machine:

```bash
unity-mcp-cli install-unity                  # latest stable Editor (installs Unity Hub if needed)
unity-mcp-cli install-unity --path ./MyGame  # the version this project needs
unity-mcp-cli create-project ./MyGame
```

Teams can hand out access with an enrollment code: `unity-mcp-cli install-plugin --enroll <code>` (or `--enroll-stdin` to keep it out of shell history).

## Option 3: OpenUPM CLI

```bash
openupm add com.ivanmurzak.unity.mcp
```

## Extensions

Optional tool packs: Animation, Cinemachine, InputSystem, Navigation, ParticleSystem, ProBuilder, Splines, Terrain, Tilemap, Timeline, AssetLibrary (Unity 6000.0 or newer). Install them from the **Extensions** section of the AI Game Dev window, or:

```bash
unity-mcp-cli install-extension --list
unity-mcp-cli install-extension Tilemap ./MyGame
```

Every extension is also on OpenUPM. Use this when the window or the CLI does not list a new one yet:

```bash
openupm add com.ivanmurzak.unity.mcp.assetlibrary
```

Each extension has a README under [extensions/](https://github.com/IvanMurzak/Unity-MCP/tree/main/extensions) in the repository.

## Update and remove

```bash
unity-mcp-cli update ./MyGame          # plugin + extensions, then the CLI itself
unity-mcp-cli update --check ./MyGame  # report only; exit code 2 when something is outdated
unity-mcp-cli remove-plugin ./MyGame
```

The plugin shows an update popup when a newer version is on OpenUPM. To turn it off for the whole team, enable *Disable update notifications for the entire team* in **Edit > Project Settings > AI Game Developer** and commit `ProjectSettings/AI-Game-Developer-UpdateSettings.asset`.

## Next

[Getting Started](Getting-Started) to connect your AI agent, or [Configuration](Configuration).
