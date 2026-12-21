# AdventOfCode

My solutions to the [Advent of Code](https://adventofcode.com/) puzzles, 2015 onwards, with a write-up and a
visualisation for each day. 2015 to 2017 were first written in Kotlin; everything since is Python.

**The site: https://gavinandrews.github.io/AdventOfCode/**

## Layout

```
YYYY/dayNN/            one folder per puzzle
    dayNN.py           the solution (or DayN.kt, or a notebook); reads input.txt from its own folder
    input.txt          my puzzle input            } kept here, not copied to the site
    dayNN.txt          the puzzle text            }
    test.txt, testN.txt  the puzzle's examples
    notes.md           how it was approached, with algorithm tags (front matter)
    visualisation/     build.py + template.html -> an interactive page (built from the real input)
tools/site/            the site generator (build_site.py), the algorithm vocabulary, styles, a checker
tools/viz/             the visualisation kit and helpers used to make the pages
docs/                  the generated site, served by GitHub Pages (do not edit by hand)
lost-and-found/        old Kotlin files from before the reorganisation
```

## The site

```
python tools/site/build_site.py     # rebuild docs/
python tools/site/check_site.py     # load every published visualisation in headless Chrome
```

The site has a page per year and per day (approach, algorithms, code, visualisation), and an
all-time [algorithms page](docs/algorithms.html) linking every technique to the days that use it.

Advent of Code's author asks that puzzle inputs and puzzle text are not republished, so the
generator never copies `input.txt` or `dayNN.txt`, and the published visualisations keep only the
puzzles' example data (it refuses to publish a page that still contains a run of the real input).
Everything stays in this repository; only `docs/` is published.

To publish on GitHub: push this repository, then in Settings > Pages choose "Deploy from a branch",
branch `master`, folder `/docs`.
