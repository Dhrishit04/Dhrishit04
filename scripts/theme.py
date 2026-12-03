"""Shared helpers for every generated SVG: light-theme twins and reduced-motion support.

Generators draw in the dark palette only. `write_themed(path, svg)` writes
`name.svg` (dark) and `name-light.svg`, where the light file is the same drawing
with each dark-palette colour swapped for its light counterpart. The README picks
between them with <picture> + prefers-color-scheme, as it already does for the snake.
"""
import os
import re

# dark -> light. Language colours and other one-off hues are left untouched.
PALETTE = {
    "#0D1117": "#FFFFFF",   # page background
    "#161B22": "#F6F8FA",   # raised surface
    "#0D2137": "#DDF4FF",   # tinted surface
    "#21262D": "#D8DEE4",   # grid lines
    "#30363D": "#D0D7DE",   # borders
    "#C9D1D9": "#1F2328",   # body text
    "#8B949E": "#57606A",   # muted text
    "#00D9FF": "#0A7EA4",   # brand accent (darkened for contrast on white)
    "#A371F7": "#8250DF",
    "#D2A8FF": "#8250DF",
    "#7EE787": "#1A7F37",
    "#FF7B72": "#CF222E",
    "#FFBD2E": "#BF8700",
    "#FFFFFF": "#0D1117",   # white points/glints become dark on a light page
    "#0E4429": "#9BE9A8",   # contribution levels 1-4: GitHub's dark greens -> light greens
    "#006D32": "#40C463",
    "#26A641": "#30A14E",
    "#39D353": "#216E39",
}
_RE = re.compile("|".join(re.escape(k) for k in PALETTE), re.IGNORECASE)

# Final-frame styles for viewers with "reduce motion" on: stop CSS animation and
# show every element in its finished state instead of its hidden starting state.
REDUCED_MOTION = (
    "@media (prefers-reduced-motion: reduce){"
    "*{animation:none!important}"
    ".in,.pt,.ar,.lit{opacity:1!important}"
    ".bar{transform:none!important}"
    ".ln,.ring{stroke-dashoffset:0!important}"
    "}"
)


def lightify(svg):
    return _RE.sub(lambda m: PALETTE[m.group(0).upper()], svg)


def with_reduced_motion(svg):
    """Inject the reduced-motion block into the first <style> element."""
    return svg.replace("</style>", REDUCED_MOTION + "</style>", 1) if "</style>" in svg else svg


def write_themed(path, svg):
    svg = with_reduced_motion(svg)
    base, ext = os.path.splitext(path)
    with open(path, "w") as f:
        f.write(svg)
    with open(f"{base}-light{ext}", "w") as f:
        f.write(lightify(svg))
    return [os.path.basename(path), os.path.basename(f"{base}-light{ext}")]
