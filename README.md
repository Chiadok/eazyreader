# EazyReader

Markdown, made readable.

EazyReader is a free Markdown reader for Mac and PC. It opens your `.md` files in a calm reading view: real headings, a comfortable line length, and no raw syntax in the way. Group plans, notes, and specs into Reading Rooms. The app runs locally. Reading never changes your file.

**Free for Mac and PC.**

[Download for Mac and Windows](https://eazyreader.ai/#download) · [Add to Chrome](https://chromewebstore.google.com/detail/eazyreader/henkmonikfmdnmomadggbadhgbbicmmm) · [Add to Firefox](https://addons.mozilla.org/firefox/addon/eazyreader/) · [Add to Cursor](https://eazyreader.ai/cursor) · [Website](https://eazyreader.ai)

![EazyReader wordmark and app, with the line Free for Mac and PC](docs/screenshots/hero-readable-a-1600x900.png)

![EazyReader reading a Markdown document in a calm reading view](docs/screenshots/app-window.png)

## This repository

This is the public storefront for EazyReader. It holds docs and MCP setup examples. The app source is not published here. EazyReader is proprietary freeware from Dataholm LLC DBA EazyReader.

Related public repositories:

- [Chiadok/eazyreader-linux](https://github.com/Chiadok/eazyreader-linux) : Linux preview downloads, checksums, and issues
- [Chiadok/eazyreader-cursor-plugin](https://github.com/Chiadok/eazyreader-cursor-plugin) : Cursor plugin for the EazyReader MCP (MIT)
- [Chiadok/eazyreader-easyread-tinker](https://github.com/Chiadok/eazyreader-easyread-tinker) : Markdown restyle fine-tune on Tinker (MIT). Training is complete (v1 and v2).

## Get the app

The Mac and PC apps are available now. They are not coming soon.

- [Download for Mac](https://eazyreader.ai/#download) (macOS 26 or later; signed and notarized)
- [Download for Windows](https://eazyreader.ai/#download) (Windows 10 and 11)

Free, and you do not need an account to use the app. Downloads come from the website. On Windows, the installer is not code-signed yet, so Windows may show a SmartScreen warning. Click More info, then Run anyway.

On a supported Mac, optional on-device AI runs with Apple Intelligence. AI is Mac only.

## Browser extensions

Chrome, Firefox, and Comet are live. Safari is coming soon.

- [Add to Chrome](https://chromewebstore.google.com/detail/eazyreader/henkmonikfmdnmomadggbadhgbbicmmm)
- [Add to Firefox](https://addons.mozilla.org/firefox/addon/eazyreader/)
- Comet uses the [Chrome Web Store listing](https://chromewebstore.google.com/detail/eazyreader/henkmonikfmdnmomadggbadhgbbicmmm). There is no separate Comet store page.

Read Markdown on a clean page in the browser. No account needed.

## MCP and Cursor

Give your coding agent a way to hand you a readable view of the long Markdown it writes.

- Public MCP (Streamable HTTP): `https://eazyreader.ai/mcp`
- One-click Cursor install: [eazyreader.ai/cursor](https://eazyreader.ai/cursor)
- Official Cursor deeplink:

```text
cursor://anysphere.cursor-deeplink/mcp/install?name=eazyreader&config=eyJ1cmwiOiJodHRwczovL2VhenlyZWFkZXIuYWkvbWNwIn0=
```

Or add this to `.cursor/mcp.json` in a project, or to `~/.cursor/mcp.json` for every project:

```json
{
  "mcpServers": {
    "eazyreader": {
      "url": "https://eazyreader.ai/mcp"
    }
  }
}
```

A copy of that snippet is in [`examples/mcp/mcp.json`](examples/mcp/mcp.json).

No sign-in is needed for the public MCP. Setup details for Cursor, Claude, and other tools are on [Integrations](https://eazyreader.ai/integrations) and [Made for agents](https://eazyreader.ai/agents).

The [eazyreader-cursor-plugin](https://github.com/Chiadok/eazyreader-cursor-plugin) repository is public and MIT licensed. It is not in the Cursor Marketplace yet. That plugin uses the read-only Muse MCP at `https://eazyreader.ai/mcp/muse`, which is a different URL from the public MCP above. The site explains both.

## Linux preview

Linux builds are a community preview (Omarchy, Arch, Hyprland, and other x86_64 desktops). Downloads, checksums, and Linux issues live in [Chiadok/eazyreader-linux](https://github.com/Chiadok/eazyreader-linux). The app source is not in that repository either.

## Markdown restyle on Tinker

A public experiment that fine-tunes Inkling 2 Mini to restyle flattened Markdown for easier reading, without changing the words. Training is complete (v1 and v2). Code, data notes, and evals are in [Chiadok/eazyreader-easyread-tinker](https://github.com/Chiadok/eazyreader-easyread-tinker). That repository is MIT licensed. The EazyReader app source is still not published there.

## Discussions and issues

- Questions and ideas: use [Discussions](https://github.com/Chiadok/eazyreader/discussions) in this repository once it is live
- Linux bugs and Linux feedback: [eazyreader-linux issues](https://github.com/Chiadok/eazyreader-linux/issues)
- Cursor plugin issues: [eazyreader-cursor-plugin issues](https://github.com/Chiadok/eazyreader-cursor-plugin/issues)
- Tinker experiment issues: [eazyreader-easyread-tinker issues](https://github.com/Chiadok/eazyreader-easyread-tinker/issues)

## Privacy and terms

The app runs locally. Your documents stay on your computer.

- [Privacy](https://eazyreader.ai/privacy)
- [Terms](https://eazyreader.ai/terms)
- [Support](https://eazyreader.ai/support)

## License

The EazyReader app is proprietary freeware. It is free to use and is not open source.

The docs and MCP examples in this repository are under the MIT License. See [LICENSE](LICENSE) and [NOTICE](NOTICE).

EazyReader is a trademark of Dataholm LLC.
