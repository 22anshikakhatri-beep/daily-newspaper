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

### 2. Research (about 25 to 40 searches, directed, not a fixed list)
Cover the last 24 hours (up to 72 hours on Mondays, to include the weekend). Don't read from a fixed list of sites. Instead, plan your searches before you start:

- **Start from yesterday's blind spot.** Read the previous issue's `blind_spot` and make at least two or three searches aimed squarely at what it said was missing (for example India, design craft, Europe, a beat with no story). The same gap shouldn't appear two days running.
- **Write a short search plan**: three to five targeted queries per beat below, phrased around today's date and specific angles (for example "Figma OR Canva OR Adobe launch this week", "India startup funding round December 15", "Nifty rupee foreign investors today"), not generic "AI news". Then follow the threads that turn up: when one result points to something bigger, chase it.
- **Vary where you look.** Mix wire and newspaper reporting, company blogs and filings, trade press, newsletters, Hacker News, Product Hunt and Indian outlets. Don't take more than two stories from the same outlet.

Beats:
- **AI**: model launches, lab news, research, policy, safety, chips and infrastructure
- **Tech**: big tech companies, platforms, regulation
- **Product and design**: Figma, Adobe, Canva, design tools, notable launches, product strategy, design leadership
- **VC and startups**: big rounds, funds, IPOs, M&A, India startup news
- **Markets**: the latest close for India (Nifty, Sensex, rupee, foreign investor flows), the US (S&P 500, Nasdaq), and any other market that moved a lot (Taiwan, Japan, Korea, Singapore, Europe, Hong Kong), plus oil. Look for the one move worth explaining.
- **What's new**: new AI models, tools, frameworks, design tools and skills launched or trending in the last few days (Product Hunt, Hacker News, Hugging Face, company blogs, newsletters).
- **Voices**: for a sample of the people in `voices.md`, search for what they said publicly in the last day or two (posts quoted in news, newsletters, podcasts, interviews, blogs). Don't log in to X or scrape it.
- **MBA desk**: something that HBS, GSB or Columbia students would be discussing this week: a strategy story, a case-like decision, a finance concept in the news.

Prefer primary sources (company posts, filings, central-bank releases) plus independent reporting. Open the pages, don't rely on search snippets. Aim for at least two sources per story from different outlets.

### 3. Choose
- **The number of front-page stories adapts to the day: 2 to 7.** A story earns its place only if it's genuinely worth the reader's time. A quiet day gets two or three stories with a bit more depth; never pad. Balance the beats, with no more than three on AI alone. Lead with the story that matters most to the reader, not the loudest.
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
- `weather`: `{as_of, scale, rows: [{place, move}], sources}`. One row each for India and the US, plus any other market that moved notably (Taiwan, Japan, Korea, Singapore, Europe...). `move` is one plain sentence: the index's full name the first time it might be unfamiliar, the percentage (never points alone), and the concrete cause in a few words. No vague verdicts like "a big day down" or "a soft week": say what happened and why. `scale` is one line reminding the reader what counts as a big move.
- `money_story`: `{title, body, takeaway, term: {word, meaning}, sources}`. One market or company move explained from scratch for someone without a finance background: what moved, why investors cared, and what it says about the business or economy. The reader is heading for an MBA, so teach the reasoning, not just the number. Pick something different from the front page. `term` explains one finance term with a worked example from today's news (for example basis point, valuation, P/E ratio, bond yield, market cap, IPO lock-up). Don't repeat a term used in an earlier issue.
- `whats_new[]`: 2 to 4 of `{name, maker, what, why, verdict, try, sources}`. New tools, models, frameworks or skills launched or trending in the last few days. `what` is plain English; `why` says why people are talking about it; `verdict` says honestly whether it's hype or real; `try` says whether and how the reader could try it. Favour things relevant to product, design and AI work. Skip anything already covered on the front page.
- `voices[]`: `{who, role, quote, context, url}`. Quotes must be exact and sourced. If you have to paraphrase, say so in `context`. 3 to 6 voices.
- `mba`: `read {title, body, source}`, `learn {title, body, note}`, `question {prompt, side_a, side_b}`
- `blind_spot`: one honest paragraph on what this issue probably missed.

All values are plain text, never HTML. Lengths: about 170 to 230 words per story, up to 280 for the lead. Rich but not padded: the reader liked the depth of the first draft but found it a little long.

### 5. Check, with a separate reviewer
First, check it yourself:
- Run the checklist at the end of `style.md`, including the banned-phrases search. Rewrite each hit.
- Make sure the JSON parses: `python3 -c "import json;json.load(open('editions/YYYY-MM-DD.json'))"`.

Then hand it to a separate reviewer before publishing. Use the Agent tool to start one `general-purpose` agent with `model: "sonnet"`. Its prompt should say: read `review.md` in the repo, follow it, and review the draft at `editions/YYYY-MM-DD.json`. Give it the repo path. The reviewer starts fresh, has not seen your research, and reports problems without editing files.

- Fix every problem the reviewer reports, unless you can show it's wrong by re-opening the source. Cut anything that can't be verified.
- If the reviewer's verdict was `fix first`, run the reviewer once more on the fixed draft. Don't loop more than twice; after that, cut whatever is still disputed and publish.
- If the Agent tool isn't available, re-open every source yourself and check each number, name, date and quote, then publish.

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
  - one line of market weather for India and the US, and the money story's title
  - the MBA question with its two sides
  - a "Read the full paper" link to the site
- No attachments.

### If something fails
- If the push fails, retry once. If it still fails, email the issue anyway with a note that the site will catch up.
- If Gmail fails, still publish the site.
- At the end, reply with a two-line summary: the lead headline, and anything that went wrong.
