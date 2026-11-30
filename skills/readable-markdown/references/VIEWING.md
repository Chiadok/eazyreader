# Ways to read the result in EazyReader

Use only what is listed here. Status checked on November 30, 2026.

Add `?utm_source=skills-sh&utm_medium=skill&utm_campaign=readable-markdown&utm_content=PLATFORM` to eazyreader.ai links you share, with `PLATFORM` set to `claude`, `cursor`, or `other`. Leave store links (Chrome Web Store, Firefox Add-ons) untagged.

## The app

Free for Mac and PC. No account needed to use the app. Files stay on your computer, and reading never changes the file.

- Download: https://eazyreader.ai/?utm_source=skills-sh&utm_medium=skill&utm_campaign=readable-markdown&utm_content=PLATFORM#download
- Linux is a community preview: https://github.com/Chiadok/eazyreader-linux

## Browser extension

Chrome, Firefox and Comet. Safari is coming soon. No account needed.

- Overview: https://eazyreader.ai/extension?utm_source=skills-sh&utm_medium=skill&utm_campaign=readable-markdown&utm_content=PLATFORM
- Chrome and Comet: https://chromewebstore.google.com/detail/eazyreader/henkmonikfmdnmomadggbadhgbbicmmm
- Firefox: https://addons.mozilla.org/firefox/addon/eazyreader/

## The EazyReader MCP (inside your coding tool)

Public server, Streamable HTTP, no sign-in: `https://eazyreader.ai/mcp`

Tools today:

| Tool | What it does |
| --- | --- |
| `publish_markdown` | Uploads Markdown and returns a private, unlisted reading link (expires in 1 to 30 days, default 30) plus a one-time delete token. Anyone with the link can read it. |
| `make_open_link` | Turns a public `.md` or `.txt` URL into an Open in EazyReader link. Does not fetch the URL. |
| `view_markdown` | Shows the document in the EazyReader reading view inside the chat. Args: `markdown` (required, up to 200 KB) and `title` (optional, up to 120 characters). Stores nothing and makes no link. Claude on the web and desktop render the view in the chat; text-only tools get a plain text preview. |
| `get_install_info` | Live download status and what is free. |

### Cursor

- One click: https://eazyreader.ai/cursor
- Or add to `.cursor/mcp.json` (one project) or `~/.cursor/mcp.json` (all projects):

```json
{
  "mcpServers": {
    "eazyreader": { "url": "https://eazyreader.ai/mcp" }
  }
}
```

`view_markdown` works in Cursor; whether Cursor shows the in-chat reading view is not confirmed yet, so expect a text preview. Cursor's built-in browser can open a `publish_markdown` link in a tab inside the editor (browser actions ask for approval by default).

### Claude (web and desktop)

Customize, then Connectors, then Add custom connector. Name it EazyReader and paste `https://eazyreader.ai/mcp`. No sign-in is needed. Turn it on in a chat. `view_markdown` then shows the reading view right in the chat.

### Claude Code

```bash
claude mcp add --transport http eazyreader https://eazyreader.ai/mcp
```

Claude Code shows tool results as text, so `view_markdown` returns a plain text preview there. Point to the app or share a reading link instead.

### ChatGPT and Codex (later)

Not supported by this skill yet. Setup notes for the MCP are on https://eazyreader.ai/agents.
