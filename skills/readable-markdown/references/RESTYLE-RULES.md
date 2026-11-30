# Restyle rules, with an example

These rules match the public EazyReader restyle experiment (https://github.com/Chiadok/eazyreader-easyread-tinker, `easyread/rules.py`).

## Allowed changes

| Change | Allowed |
| --- | --- |
| Add or fix heading levels | Yes |
| Split a paragraph at a sentence boundary | Yes, so each paragraph has 3 sentences or fewer |
| Turn a run-in list into a bulleted or numbered list | Yes, keeping each item's words |
| Bold one key term per section, first use | Yes |
| Add a TL;DR blockquote that quotes sentences word for word | Yes, one, under the title |
| Add, drop, reorder, or reword any word | Never |
| Touch code blocks, inline code, URLs, tables, front matter | Never |

## Picking the bold term

Choose the word (5 letters or more, not a common filler word) that repeats most within the section. Bold its first appearance outside code and links. Skip the section if nothing repeats.

## Picking the TL;DR

Take the first sentence of the first paragraph under each of the first three headings, in order, and quote them exactly, without bold.

## Example

Before:

```markdown
# Launch plan
## Goals
We want more readers this quarter. The launch covers the app, the extension and the docs site. Each piece ships with screenshots. Support answers questions in the forum. Readers can switch to Source anytime.
## Risks
Store review can take a week. Three risks remain: the docs site may lag the app; screenshots may go stale; the installer may warn on first run.
```

After:

```markdown
# Launch plan

> **TL;DR:** We want more readers this quarter. Store review can take a week.

## Goals

We want more **readers** this quarter. The launch covers the app, the extension and the docs site. Each piece ships with screenshots.

Support answers questions in the forum. Readers can switch to Source anytime.

## Risks

Store review can take a week. Three risks remain:

- the docs site may lag the app
- screenshots may go stale
- the installer may warn on first run
```

Every word from "Before" is still there, in the same order.
