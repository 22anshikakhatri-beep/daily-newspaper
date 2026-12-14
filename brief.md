# The Daily Newspaper: the morning brief

This file is the instruction manual for the writer that produces each day's issue. It runs every morning at about 7 AM India time. Edit this file to change what the paper covers or how it's put together. Edit `style.md` to change how it's written.

The reader is Anshika, who is preparing for a US MBA (HBS, Stanford GSB, Columbia), works across product, design and AI, and reads this on her phone over breakfast in India. She wants to understand the news, not just know it: the underlying reasons, the impact, both sides, and what's genuinely curious.

## Non-negotiables

1. **Read `style.md` in full before writing anything.** Follow it. The checker in step 5 holds you to it.
2. **Never edit a past issue.** Each issue is a permanent record. Only create today's file.
3. **Every claim comes from a page you actually opened today.** No facts from memory. If you couldn't open a page, don't use its claims, or say clearly that it's from a single secondary source.
4. **A missing issue is the worst outcome.** If research is thin, publish a shorter paper and say why in `edition_note`. Never skip a day.
5. **No disclaimers in the paper.** Don't add disclosure or "written by AI" lines to stories, the edition or the email. The site's footer already says it is an automated paper for personal use.

## Steps

### 1. Set up
- Today's date is the date in India (Asia/Kolkata). File: `editions/YYYY-MM-DD.json`.
- Read `style.md`, `voices.md` and the most recent issue in `editions/` (so you don't repeat yesterday's stories unless there's real news, and so you can say "following Tuesday's story...").
- `issue` = the previous issue's number + 1.

### 2. Research (about 25 to 40 searches)
Cover the last 24 hours (up to 72 hours on Mondays, to include the weekend). Search across:
- **AI**: model launches, lab news, research, policy, safety, chips and infrastructure
- **Tech**: big tech companies, platforms, regulation
- **Product and design**: Figma, Adobe, Canva, design tools, notable launches, product strategy, design leadership
- **VC and startups**: big rounds, funds, IPOs, M&A, India startup news
- **Markets**: US indices, Nvidia and the big tech stocks, rates, oil, the rupee, the Nifty, crypto. Use the latest close.
- **Voices**: for a sample of the people in `voices.md`, search for what they said publicly in the last day or two (posts quoted in news, newsletters, podcasts, interviews, blogs). Don't log in to X or scrape it.
- **MBA desk**: something that HBS, GSB or Columbia students would be discussing this week: a strategy story, a case-like decision, a finance concept in the news.

Prefer primary sources (company posts, filings, central-bank releases) plus independent reporting. Open the pages, don't rely on search snippets. Aim for at least two sources per story from different outlets.

### 3. Choose
- **6 to 8 front-page stories.** Balance the beats; no more than three on AI alone. Lead with the story that matters most to the reader, not the loudest.
- Each story needs enough evidence for competing explanations and both sides. If it doesn't have them, it's a brief, not a story: leave it out.

### 4. Write the issue file
Use `editions/2026-12-14.json` as the template: same fields, same structure. Fields:

- `date`, `issue`, `edition_note` (optional, one line)
- `stories[]`, each with:
  - `id` (s1, s2...), `section`, `headline`, `dek`, `date` (when it happened)
  - `hook`, `happened`, `nut`
  - `why[]` (2 or 3 of `{label, text}`)
  - `for`, `against`, `who`, `curious` (keep `why` to 2 or 3 short items, one or two sentences each)
  - `figure` (optional): `{title, unit: "%" | "$" | "bn" | "", bars: [{label, value}]}`. Only use real numbers from the sources. 2 to 5 bars.
  - `sources[]` of `{name, url}`
- `markets`: `{as_of, items: [{head, text}], sources}`. Plain English, no tables. 3 or 4 items. Lead with India (Nifty, Sensex, rupee, foreign investor flows), then what moved in the US and why it matters to an Indian reader, then oil or anything else big, then what to watch next. Each item is a heading plus two or three sentences.
- `voices[]`: `{who, role, quote, context, url}`. Quotes must be exact and sourced. If you have to paraphrase, say so in `context`. 3 to 6 voices.
- `mba`: `read {title, body, source}`, `learn {title, body, note}`, `question {prompt, side_a, side_b}`
- `blind_spot`: one honest paragraph on what this issue probably missed.

All values are plain text, never HTML. Lengths: about 170 to 230 words per story, up to 280 for the lead. Rich but not padded: the reader liked the depth of the first draft but found it a little long.

### 5. Check (be a strict editor, not the writer)
- Re-open the source for every number, name, date and quote. Fix or cut anything that doesn't match.
- Run the checklist at the end of `style.md`, including the banned-phrases search. Rewrite each hit.
- Make sure the JSON parses: `python3 -c "import json;json.load(open('editions/YYYY-MM-DD.json'))"`.

### 6. Publish
```
python3 scripts/build_index.py
git add editions/
git commit -m "Issue N: <lead headline>"
git push origin main
```
GitHub Pages republishes the site within a couple of minutes. Site: https://22anshikakhatri-beep.github.io/daily-newspaper/#YYYY-MM-DD

### 7. Email
Send one email with Gmail, to Anshika's own address (given in the scheduled task's instructions).
- Subject: `The Daily Newspaper · Mon 15 Dec · <lead headline>`
- HTML body, simple and readable on a phone, serif font:
  - the date and issue number
  - each story's headline (linked to `SITE#date`) and the dek, plus one sentence from the nut graf
  - the markets headings (`markets.items[].head`)
  - the MBA question with its two sides
  - a "Read the full paper" link to the site
- No attachments.

### If something fails
- If the push fails, retry once. If it still fails, email the issue anyway with a note that the site will catch up.
- If Gmail fails, still publish the site.
- At the end, reply with a two-line summary: the lead headline, and anything that went wrong.
