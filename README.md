# sushitasty's games

A GitHub Pages site that hosts my games. It will live at https://sushitasty.github.io

## Layout

- `index.html` – home page listing every game
- `games.js` – the list of games shown on the home page
- `games/<game-name>/index.html` – one folder per game

## Adding a game

1. Make a folder in `games/` (lowercase, dashes, e.g. `space-dodge`).
2. Save the game's HTML there as `index.html`.
3. Add an entry for it in `games.js`.

## Saved progress

All games share one browser storage, so `save-namespace.js` (loaded first in every game) keeps each game's
saves under `sg:<game-folder>:`. That lets the "Reset progress" button on a game's card clear just that game.
After adding or updating a game, run `python3 tools/add-save-namespace.py`: it adds the script to the new file and
refreshes `legacy-saves.js`, the list of save names games used before, which the home page uses to move old saves
into the right game so Reset can find them.

