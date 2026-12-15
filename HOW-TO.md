# Pac-Man graph in the ivory theme

## Option 1: use it right now (static picture of your current graph)
1. Copy `assets/pacman-ivory.svg` into your repo's `assets/` folder.
2. In your README, point the Pac-Man image at it:
   ```html
   <img src="assets/pacman-ivory.svg" width="100%" alt="Contribution graph">
   ```
   This is a recolour of the screenshot you sent. It looks like your graph today and has small animations (Pac-Man chomps, ghosts bob, the darkest cells softly pulse), but it does NOT update by itself.

## Option 2: keep it updating with your real data (recommended)
1. Copy `scripts/recolor_pacman.py` to `scripts/recolor_pacman.py` in your repo.
2. Copy `scripts/pacman-ivory.yml` to `.github/workflows/pacman-ivory.yml`.
3. In the repo go to Actions, pick "pacman ivory contribution graph" and run it once ("Run workflow").
4. In your README use:
   ```html
   <img src="https://raw.githubusercontent.com/RajGahoi/RajGahoi/output/pacman-ivory.svg" width="100%" alt="Contribution graph">
   ```
   The workflow runs every day, builds the real Pac-Man game from your contributions, recolours it to ivory and gold, and publishes it to the `output` branch.

I could not run the GitHub Action from here, so the workflow itself is untested. The recolour script was tested on a sample file. If the first run fails or the colours look off, send me the generated `pacman-contribution-graph.svg` from the `output` branch and I will adjust the colour map.
