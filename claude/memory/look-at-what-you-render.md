---
name: look-at-what-you-render
description: handing over a page, deck, diagram or interface change — screenshot it headlessly and look before saying it is done; small mermaid decisions; one small pull request per interface fix with before and after shots
metadata:
  type: feedback
---

before saying a visual is done, render it and look at it.

- **svg diagrams:** screenshot each one. check every label fits its box, no label sits on a line, and arrows end at box edges. size a box from its longest label, about 8.5px per character at 14px. put edge labels in clear space, never at a line's midpoint. take one shot at desktop width and one at 390px.
- **mermaid in pull request bodies:** keep each decision to 2–4 words ("under the limit?"), use at most 3 decisions, and put definitions in a box or a sentence under the chart. mermaid sizes a diamond to its text, so a long question becomes a huge diamond. skip a chart that only shows merge order; say it in one sentence.
- **interface changes:** one small pull request per fix, each branched from main so it can merge alone. stack only when two fixes touch the same lines. show before and after screenshots at two widths as pictures in the body, never as links: a table with a before row and an after row, one column per width. work through the whole list without stopping to ask.

**Why:** pictures in the body are easier to review than links to click (asked on 2026-12-30 for pull requests #132 to #135). a long name spilling out of a fixed-width box shipped in a deck, and i sent back a screenshot: "be mindful of this please". flowcharts with long decisions were "hard to read". small interface pull requests can each be reviewed and merged alone.

**How to apply:** use playwright's headless chromium from `~/Library/Caches/ms-playwright` with `--screenshot` and `--window-size`. look at the image yourself before handing over. Related: [[charts-show-the-whole-set-and-the-source]].
