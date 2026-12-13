# Teaching visualisations

Code and output for the figures and animations on
<https://shashwatsharan.github.io/teaching/visualisations/>.

Each visualisation has its own folder holding **both** the code that makes it and what the code produces, so a figure can always be regenerated or changed later.

```
assets/visualisations/
  appm1360/                  one folder per course
    harmonic-series/         one folder per visualisation
      harmonic.py            code (Manim)
      harmonic-series.mp4    output video
    integral-test/
      integral_test.m        code (MATLAB)
      integral-test.svg      output image
```

## Making the output

| Tool | Command | Output |
|---|---|---|
| MATLAB | run the `.m` file | writes its `.svg` or `.png` next to itself |
| Manim | `manim -qh harmonic.py HarmonicDiverges` | `media/videos/harmonic/1080p60/HarmonicDiverges.mp4`, rename and copy here |

Keep videos short (under a minute) and small (a few MB). Prefer `.svg` for line figures and `.png` for images with lots of shading.

## Adding a new one

1. Make a new folder `assets/visualisations/<course>/<topic>/`.
2. Put the code and its output in it.
3. In `visualisations.md`, copy an existing entry and change the title, text and paths.

## Colours

Figures use the website's palette so they match the pages.

| Name | Hex |
|---|---|
| ink | `#1b1b1b` |
| muted grey | `#6b6b6b` |
| accent red | `#a8382e` |
| link blue | `#1f5fbf` |
| paper | `#fbfaf7` |
