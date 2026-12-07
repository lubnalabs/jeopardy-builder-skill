---
name: jeopardy-builder
description: Build and host a custom Jeopardy-style trivia game (team scoring, timer with music, daily doubles, final round, random sing/dance bonus rounds, themes, image/audio/video/YouTube clues). Use when the user wants to create, write questions for, or run a Jeopardy / trivia board game for a party, team event or classroom.
---

# Jeopardy Builder

A self-contained HTML app (`assets/jeopardy-builder-bonus.html`) with a Builder tab, a Preview (test mode) and a Play tab. No dependencies, no accounts, no data leaves the machine (YouTube embeds load from YouTube).

## Workflow

1. **Gather requirements**: topic/occasion, number of categories (default 5), point values (default 200–1000), teams (2–6), timer seconds, theme, and whether to include a final round and/or sing/dance bonus rounds.
2. **Generate the game JSON** (schema below) with original, accurate clues. Save it as `jeopardy-game.json`.
3. **Launch**: run `python scripts/serve.py [media_folder]` (from this skill's directory). It opens the app at http://localhost:8000. Pass a folder if clues, timer music or bonus rounds reference local images/audio/video by relative filename.
4. In the app: Builder tab → paste the JSON into "Paste game JSON to load it" (or "Open JSON file") → **Preview (test mode)** to check, then **Play game**. The user can edit anything in the Builder; drafts autosave in the browser.

If the user only wants the app, skip steps 1–2 and just launch it.

## Game JSON schema

```json
{
  "code": "PARTY1",
  "title": "Game title",
  "subtitle": "Optional",
  "theme": "classic",
  "points": [200, 400, 600, 800, 1000],
  "timer": 60,
  "timerMusic": "",
  "teams": ["Red", "Blue"],
  "deduct": false,
  "categories": [
    { "name": "CATEGORY",
      "noTimer": false,
      "clues": [
        { "q": "Clue text", "a": "Answer",
          "qMedia": "", "qType": "", "qStart": "", "qEnd": "",
          "aMedia": "", "aType": "", "aStart": "", "aEnd": "",
          "dd": false }
      ] }
  ],
  "final": { "category": "", "time": 30, "clue": "", "answer": "" },
  "bonus": {
    "sing":  { "on": false, "title": "🎤 Team sing-along!", "warn": "Get ready!",
               "wMedia": "", "wStart": "", "wEnd": "",
               "mMedia": "", "mStart": "", "mEnd": "", "text": "lyrics",
               "low": 200, "high": 300,
               "teams": { "Red": { "mMedia": "", "mStart": "", "mEnd": "", "text": "" } } },
    "dance": { "on": false, "title": "💃 Team dance-off!", "warn": "Get ready!",
               "wMedia": "", "wStart": "", "wEnd": "", "mMedia": "", "mStart": "", "mEnd": "",
               "text": "", "low": 200, "high": 300, "teams": {} }
  }
}
```

- `theme`: classic, thanksgiving, halloween, diwali, holiday, gameday, party.
- Each category needs exactly one clue per entry in `points`, in the same order.
- `dd: true` marks a Daily Double; use at most one or two per board.
- Media fields (`qMedia` for the question, `aMedia` for the answer) take an https URL, a YouTube link (`qStart`/`qEnd` in seconds), or a relative filename served from the media folder. Leave blank for text-only clues.
- `timerMusic`: optional mp3 filename (in the media folder) or https mp3 link, played during the answer timer. `noTimer: true` on a category turns the timer off for it.
- `bonus`: optional random sing / dance rounds. When `on`, the round interrupts the game at a random moment: the warning media (`wMedia`) plays, a random team is picked, and its song/dance (`mMedia` YouTube link, lyrics or instructions in `text`) is shown. `teams.<name>` overrides the default entry for that team. `low`/`high` are the points if the audience liked/loved it. Start/end times accept seconds or `m:ss`.
- Teams can be omitted for a host-scored game (required for bonus rounds, which pick a team).
- Files uploaded through the Builder UI last only for the session; URLs and relative filenames persist in the JSON.

## Guidelines

- Verify factual clues; make difficulty rise with point value.
- Don't use copyrighted images/audio unless the user supplies them; prefer text clues or user-provided media.
- Requires Python 3 only for the local server. The HTML can also be opened directly, but YouTube embeds won't play from `file://`.
