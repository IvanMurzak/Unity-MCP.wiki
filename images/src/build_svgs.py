"""Regenerate the wiki images with the shared svgkit style.

Usage (from the wiki root): py -3 images/src/build_svgs.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import svgkit as K  # noqa: E402

OUT = os.path.dirname(HERE)


def hero():
    cx, cy = 980, 190
    pills = [("rql-query", 780, 64), ("rql-mutate", 1036, 64), ("script-execute", 772, 284), ("tests-run", 1046, 284)]
    wires, chips = [], []
    for i, (t, x, y) in enumerate(pills):
        s, w = K.pill(x, y, t)
        chips.append(s)
        px, py = x + w / 2, y + 17
        d = ((px - cx) ** 2 + (py - cy) ** 2) ** 0.5
        ex, ey = cx + (px - cx) * 82 / d, cy + (py - cy) * 82 / d  # stop at the outer orbit ring
        wires.append(K.wire(f"M{px} {py} L{ex:.1f} {ey:.1f}", color=K.BLUE if i % 2 == 0 else K.RED_TEXT, dur=2.4, begin=i * 0.6))
    core = K.mark(cx, cy, 64)
    return K.hero("Unity ", "MCP", "AI Game Developer",
                  ["AI skills, MCP tools and a CLI", "for the Unity Editor and your game."],
                  ["Unity 2022.3+", "RQL", "Skills", "CLI"],
                  right="".join(wires) + "".join(chips) + core,
                  label="Unity MCP: AI skills, MCP tools and a CLI for the Unity Editor and your game",
                  accent_fx="flow")


def architecture():
    y, h, w = 90, 112, 250
    xs = [40, 330, 620, 910]
    cards = [("AI agent", "Claude Code, Codex,", "Cursor, Copilot, …", "blue"),
             ("MCP server", "GameDev-MCP-Server", "shared by 3 engines", "red"),
             ("Unity plugin", "Editor + Runtime", "UPM package", "green"),
             ("Unity API", "runs on the", "main thread", "yellow")]
    body = [K.eyebrow(40, 48, "How it works")]
    for i, label in enumerate(["MCP", "SignalR", "calls"]):
        x1, x2 = xs[i] + w, xs[i + 1]
        body.append(K.wire(f"M{x1} {y + h / 2} L{x2} {y + h / 2}", dur=1.6, begin=i * 0.5))
        body.append(f'<text x="{(x1 + x2) / 2}" y="{y - 12}" text-anchor="middle" class="s" font-size="16" fill="{K.SECOND}">{label}</text>')
    for x, (t, s1, s2, a) in zip(xs, cards):
        body.append(K.card(x, y, w, h, t, s1, accent=a, sub2=s2))
    notes = [("Cloud (default)", "connects to ai-game.dev/mcp", "sign in once per machine", "red"),
             ("Custom", "starts a local server", "or uses your own URL", "blue"),
             ("Port", "derived from the project path", "20000–29999, no setup", "green")]
    for i, (t, s1, s2, a) in enumerate(notes):
        body.append(K.card(40 + i * 380, 240, 360, 112, t, s1, accent=a, sub2=s2))
    return K.panel(1200, 390, "".join(body), label="Architecture: AI agent, MCP server (GameDev-MCP-Server), Unity plugin, Unity API")


def rql_loop():
    y, h, w = 90, 112, 250
    xs = [40, 330, 620, 910]
    cards = [("rql-schema", "discover", "sources, types, calls", "blue"),
             ("rql-query", "read", "objects | where …", "green"),
             ("rql-mutate", "change", "… | set / call", "red"),
             ("verify", "check", "screenshot, tests", "yellow")]
    body = [K.eyebrow(40, 48, "The RQL loop")]
    for i in range(3):
        body.append(K.wire(f"M{xs[i] + w} {y + h / 2} L{xs[i + 1]} {y + h / 2}", dur=1.6, begin=i * 0.5))
    body.append(K.wire(f"M{xs[3] + w / 2} {y + h} C {xs[3] + w / 2} 285, {xs[0] + w / 2} 285, {xs[0] + w / 2} {y + h}",
                       color=K.RED_TEXT, dur=4.5))
    for x, (t, s1, s2, a) in zip(xs, cards):
        body.append(K.card(x, y, w, h, t, s1, accent=a, mono_title=True, sub2=s2))
    body.append(f'<text x="600" y="312" text-anchor="middle" class="s" font-size="17" fill="{K.SECOND}">the agent repeats the loop until the task is done</text>')
    return K.panel(1200, 340, "".join(body), label="RQL loop: discover with rql-schema, read with rql-query, change with rql-mutate, verify")


def terminal():
    lines = [
        {"cmd": "npm install -g unity-mcp-cli"},
        {"cmd": "unity-mcp-cli install-plugin ./MyGame"},
        {"out": [("muted", "  # adds com.ivanmurzak.unity.mcp and the OpenUPM registry to the manifest")]},
        {"cmd": "unity-mcp-cli login"},
        {"out": [("muted", "  # opens the browser to sign in to ai-game.dev (no token to paste)")]},
        {"cmd": "unity-mcp-cli open ./MyGame"},
        {"cmd": "unity-mcp-cli wait-for-ready ./MyGame"},
        {"cmd": "unity-mcp-cli setup-skills claude-code ./MyGame"},
    ]
    return K.terminal(lines, title="~/MyGame", hold=8.0, label="Terminal: install unity-mcp-cli, install the plugin, sign in, open the project, generate skills")


K.write(os.path.join(OUT, "hero.svg"), hero())
K.write(os.path.join(OUT, "architecture.svg"), architecture())
K.write(os.path.join(OUT, "rql-loop.svg"), rql_loop())
K.write(os.path.join(OUT, "cli-terminal.svg"), terminal())
