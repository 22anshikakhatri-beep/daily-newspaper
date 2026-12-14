# The Daily Newspaper

A one-page newspaper on AI, tech, product design, venture capital and markets, researched and written by Claude every morning, with both sides of every story and an MBA desk at the end.

**Read it:** https://22anshikakhatri-beep.github.io/daily-newspaper/

## How it works

1. **7 AM IST:** a Claude scheduled task follows [`brief.md`](brief.md). It researches the last 24 hours, writes the day's issue in the voice set out in [`style.md`](style.md), has a separate reviewer agent check every claim against its source (following [`review.md`](review.md)), and commits `editions/YYYY-MM-DD.json`.
2. **GitHub Pages** serves `index.html`, which reads the issue files. Every past issue stays exactly as it was published, and the date tabs open any day.
3. **Email:** the same run sends the headlines and the day's MBA question to the reader's inbox.

## Files

| File | What it is |
|---|---|
| `index.html` | The whole site: a broadsheet layout that renders any issue file |
| `editions/*.json` | One file per day, never edited after publishing |
| `editions/index.json` | The list of issues, rebuilt by `scripts/build_index.py` |
| `brief.md` | What the paper covers and the steps of each morning's run |
| `style.md` | How the paper is written |
| `review.md` | What the reviewer agent checks before an issue is published |
| `voices.md` | People whose public comments the paper follows |

## Run it yourself

Fork the repo, turn on GitHub Pages (Settings → Pages → deploy from `main`, root), and point any Claude agent at `brief.md` each morning.
