---
name: kenerate-connect
description: >
  Connect the Kenerate AI MCP server (https://mcp.kenerateai.com/mcp) so the Director Mode video
  skills can generate video, images, voice, music and avatars. Offers browser sign-in (OAuth, no
  key) or a ken_ API key, for Claude Code, Claude Desktop, claude.ai, Cursor, VS Code, Codex and
  others, then checks the connection for free. Use right after installing Director Mode, when a
  video skill finds no Kenerate tools, or when someone says "connect Kenerate", "set up the MCP",
  "Kenerate not connected", "add my ken_ key" or "/kenerate-connect".
---

# Connect Kenerate

Kenerate AI is one MCP server with 70+ video models (HappyWan, Seedance 2.5, Ken 2.5, Veo 3.1,
Kling 4…), image models (GPT Image 2.6, Nano Banana 3…), ElevenLabs voices, music, avatars,
lip-sync, dubbing and captions, all on one credit balance.

Server URL: `https://mcp.kenerateai.com/mcp` (Streamable HTTP). Setup page with every client:
https://kenerateai.com/app/mcp

## 1. Already connected?

Look for Kenerate tools (`get_balance`, `list_models`, `generate_video`; load them with one
`ToolSearch select:` call if your client defers tools). If they exist, call `get_balance`
(free) and tell the user their plan and credits. Done.

## 2. Offer the two ways

Say this (shortened to fit), then wait for the choice:

> Director Mode makes videos through **Kenerate AI**. Connect it once:
> 1. **Sign in with your browser (recommended):** no key to copy. Free account to start.
> 2. **API key:** create a `ken_` key at kenerateai.com/app/mcp → API keys.
>
> Which one? (Making videos needs a paid Kenerate plan; images work on the free plan.)

Never ask the user to paste an API key into the chat. Keys go into their own terminal or
config file.

## 3. Set it up for their client

**Claude Code: browser sign-in**

If Director Mode was installed as a plugin, the server is already registered as `kenerate`
(the plugin's `.mcp.json`). Otherwise, with the user's OK, run:

```bash
claude mcp add --transport http --scope user kenerate https://mcp.kenerateai.com/mcp
```

Then the user types `/mcp`, picks **kenerate**, chooses **Authenticate**, and allows access on
kenerateai.com in the browser that opens.

**Claude Code: API key** (the user runs this themselves, key stays out of the chat):

```bash
claude mcp add --transport http --scope user kenerate https://mcp.kenerateai.com/mcp --header "Authorization: Bearer ken_YOUR_KEY"
```

**claude.ai and Claude Desktop:** Settings → Connectors → Add custom connector → name
`Kenerate`, URL `https://mcp.kenerateai.com/mcp` → Connect → Allow on Kenerate.

**Cursor** (`~/.cursor/mcp.json`) / **VS Code** (`.vscode/mcp.json`, key `servers`) /
**Windsurf** / **Codex** (`~/.codex/config.toml`):

```json
{ "mcpServers": { "kenerate": { "url": "https://mcp.kenerateai.com/mcp" } } }
```

Add `"headers": { "Authorization": "Bearer ken_YOUR_KEY" }` for the key route. Clients without
remote MCP support: `npx -y mcp-remote https://mcp.kenerateai.com/mcp` as a stdio command.

**ChatGPT:** Settings → Apps → Advanced → Developer mode → Create app → URL
`https://mcp.kenerateai.com/mcp`, auth OAuth.

A new MCP server usually needs a restart of the client (or a new session) before its tools
appear. Say so.

## 4. Check (free)

1. `get_balance` → plan and credits.
2. `list_models(kind="video")` → confirms video access and that `kenerate/happywan` is listed.
3. Tell the user, in one line: "Kenerate connected: <plan>, <credits> credits. Try: `/director
   make a 15 s vertical ad for <your product>`."

## Troubleshooting

| Symptom | Fix |
|---|---|
| 401 / "unauthorized" | Sign in again from `/mcp`, or the key was revoked: make a new one |
| Tools missing after adding | Restart the client / start a new session |
| "Video needs a paid plan" | Images, voice and music still work; upgrade at kenerateai.com/pricing for video |
| Corporate proxy blocks the browser sign-in | Use the API key route |
| Two Kenerate servers listed | Remove the old one: `claude mcp remove kenerate` and add again |

Privacy: Kenerate receives the prompts and media you send it to generate results. Nothing else
from your machine is sent by these skills.
