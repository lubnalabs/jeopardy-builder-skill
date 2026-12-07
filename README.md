# Jeopardy Builder (Claude Code skill)

Desi Jeopardy for events: add fun categories, songs, dance and GK questions, with bonus rounds and the ability to add music.

A Claude Code skill that builds and hosts a custom Jeopardy-style trivia game: team scoring, answer timer with music, daily doubles, final round, random sing/dance bonus rounds, themes, and image/audio/video/YouTube clues.

## Install

```bash
git clone https://github.com/lubnalabs/jeopardy-builder-skill.git
cp -r jeopardy-builder-skill/jeopardy-builder ~/.claude/skills/
```

On Windows, copy the `jeopardy-builder` folder into `%USERPROFILE%\.claude\skills\`.

## Use

In Claude Code, ask: "Make me a Jeopardy game about <topic> for 4 teams." Claude writes the game JSON and launches the app locally at http://localhost:8000 (requires Python 3).

The app is a single HTML file (`jeopardy-builder/assets/jeopardy-builder-bonus.html`) and can also be used on its own.

## License

MIT
