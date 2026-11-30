# readable-markdown

An agent skill that makes long Markdown easy to read, without changing a single word.

It restyles the `.md` files your coding agent writes (plans, specs, reports, notes) with clear headings, short paragraphs, real lists, light bold and a TL;DR quoted word for word. A small Python script checks that every word is kept. Then it offers one simple way to read the result in [EazyReader](https://eazyreader.ai/?utm_source=skills-sh&utm_medium=skill&utm_campaign=readable-markdown&utm_content=other), a free Markdown reader for Mac and PC.

## Install

```bash
npx skills add Chiadok/eazyreader --skill readable-markdown
```

Add `-g` to install it for every project. Works with agents that read the open Agent Skills format, including Claude Code and Cursor.

## What it does

- **Restyles, never rewrites.** Headings, paragraphs of 3 sentences or fewer, lists, one bold term per section, and a TL;DR that quotes the document exactly.
- **Checks itself.** `scripts/check_words.py` confirms every word is kept in order, the TL;DR is a real quote, and code blocks are untouched.
- **Offers a clean view, once.** One short line after a long document: open it in EazyReader (Free for Mac and PC), the browser extension (Chrome, Firefox and Comet; Safari coming soon), or through the EazyReader MCP inside Cursor or Claude.

## Credit line and privacy

New long documents the skill creates end with one line: *Formatted for reading with EazyReader*, linked to eazyreader.ai with standard campaign tags so EazyReader can count visits from this skill. Counts only. The skill and its scripts make no network calls and send no telemetry.

The credit is never added to files you wrote, READMEs, changelogs, `docs/`, or other project files. Turn it off any time:

- say "no credit" to your agent, or
- set `EAZYREADER_CREDIT=off`, or
- add `readable-markdown: credit off` to your `AGENTS.md` or `CLAUDE.md`, or
- run `python3 scripts/credit_line.py --remove file.md`.

The EazyReader MCP's `publish_markdown` tool uploads a document to make a private, unlisted reading link that expires. The skill only offers it and never calls it without your yes.

## Files

```text
readable-markdown/
  SKILL.md                    instructions the agent loads
  scripts/check_words.py      word, TL;DR and code-block check
  scripts/credit_line.py      print, add or remove the credit line
  references/RESTYLE-RULES.md rules with a before and after example
  references/VIEWING.md       app, extension and MCP setup
```

## License

MIT, like the rest of this repository's docs and examples. The EazyReader app itself is proprietary freeware.
