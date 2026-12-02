"""Draw the README's result figures as SVG, from numbers the package docs state.

    python docs/figures/make_figures.py

Standard library only. Every number below is quoted from a document in this
repository, named beside it; change it there first, then here, and re-run.
The files are written next to this script and are deterministic.

Each SVG paints its own surface, so it reads on a light or a dark page, and
switches to dark inks where the viewer's system asks for a dark scheme.
"""

from __future__ import annotations

from dataclasses import dataclass
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent

WIDTH = 760
LABELS = 300  # the column the row names sit in
PLOT_LEFT = LABELS + 12
PLOT_RIGHT = WIDTH - 110  # room for the value at the tip of the longest bar
BAR = 20
PITCH = 38
RADIUS = 4

STYLE = """
  .surface { fill: #ffffff; }
  .ink { fill: #191919; }
  .quiet { fill: #666666; }
  .axis { stroke: #c2c2c2; }
  .up { fill: #257de0; }
  .down { fill: #ec4647; }
  text { font-family: system-ui, -apple-system, "Segoe UI", sans-serif; }
  .title { font-size: 16px; font-weight: 600; }
  .sub, .row, .value { font-size: 13px; }
  .value { font-weight: 600; }
  .note { font-size: 11px; }
  @media (prefers-color-scheme: dark) {
    .surface { fill: #191919; }
    .ink { fill: #efefef; }
    .quiet { fill: #9c9c9c; }
    .axis { stroke: #474747; }
    .up { fill: #338ced; }
    .down { fill: #eb6263; }
  }
"""


@dataclass(frozen=True)
class Row:
    name: str
    value: float
    shown: str  # the value as the figure prints it


@dataclass(frozen=True)
class Figure:
    filename: str
    title: str
    subtitle: str
    rows: tuple[Row, ...]
    scale: tuple[float, float]  # the values the plot's left and right edges stand for
    note: str
    summary: str  # for a reader who cannot see the picture


def _bar(x0: float, x1: float, y: float) -> str:
    """A bar from the baseline ``x0`` to its tip ``x1``: square at the baseline, round at the tip."""
    r = min(RADIUS, abs(x1 - x0) / 2)
    s = 1 if x1 >= x0 else -1
    tip = x1 - s * r
    sweep = 1 if s > 0 else 0
    return (
        f"M{x0:.1f},{y:.1f} H{tip:.1f} A{r:.1f},{r:.1f} 0 0 {sweep} {x1:.1f},{y + r:.1f} "
        f"V{y + BAR - r:.1f} A{r:.1f},{r:.1f} 0 0 {sweep} {tip:.1f},{y + BAR:.1f} H{x0:.1f} Z"
    )


def render(figure: Figure) -> str:
    low, high = figure.scale
    per_unit = (PLOT_RIGHT - PLOT_LEFT) / (high - low)
    zero = PLOT_LEFT + (0 - low) * per_unit
    top = 76
    bottom = top + PITCH * len(figure.rows)
    height = bottom + 40

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {height}" '
        f'width="{WIDTH}" height="{height}" role="img" aria-labelledby="t d">',
        f'<title id="t">{escape(figure.title)}</title>',
        f'<desc id="d">{escape(figure.summary)}</desc>',
        f"<style>{STYLE}</style>",
        f'<rect class="surface" width="{WIDTH}" height="{height}" rx="8"/>',
        f'<text class="ink title" x="24" y="34">{escape(figure.title)}</text>',
        f'<text class="quiet sub" x="24" y="56">{escape(figure.subtitle)}</text>',
    ]
    for i, row in enumerate(figure.rows):
        y = top + PITCH * i + (PITCH - BAR) / 2
        mid = y + BAR / 2 + 4.5
        tip = zero + row.value * per_unit
        parts.append(
            f'<text class="ink row" x="{LABELS}" y="{mid:.1f}" text-anchor="end">'
            f"{escape(row.name)}</text>"
        )
        if row.value:
            cls = "up" if row.value > 0 else "down"
            parts.append(f'<path class="{cls}" d="{_bar(zero, tip, y)}"/>')
        # The value sits past the tip of a bar that grows right, and past the
        # baseline of one that grows left, so it is never printed on the mark.
        value_x = max(tip, zero) + 8
        parts.append(
            f'<text class="ink value" x="{value_x:.1f}" y="{mid:.1f}">{escape(row.shown)}</text>'
        )
    parts.append(
        f'<line class="axis" x1="{zero:.1f}" y1="{top}" x2="{zero:.1f}" y2="{bottom}" '
        'stroke-width="1"/>'
    )
    parts.append(f'<text class="quiet note" x="24" y="{bottom + 24}">{escape(figure.note)}</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


FIGURES = (
    # contrib/discovery/README.md, the dev-seed calibration of 2026-11-09: the
    # table's 30-trial Random column, 40 pure-noise worlds per row.
    Figure(
        filename="threshold-calibration.svg",
        title="How often a search “finds” a rule in pure noise",
        subtitle="Share of 40 noise-only synthetic markets where a 30-try random search got a "
        "rule accepted. Lower is better.",
        rows=(
            Row("400 validation bars, original threshold", 78, "78%"),
            Row("400 bars, raised threshold", 20, "20%"),
            Row("1,000 bars, original threshold", 60, "60%"),
            Row("1,000 bars, base raised, same slope", 5, "5%"),
            Row("1,000 bars, raised threshold (adopted)", 0, "0% (0 of 40)"),
        ),
        scale=(0, 100),
        note="Threshold on the validation Sharpe ratio, n = distinct rules tried: original "
        "1.0 + 0.25·ln(n), raised 2.0 + 0.5·ln(n). Source: contrib/discovery/README.md",
        summary="With the old promotion threshold a random search promoted a rule in 78% of "
        "pure-noise worlds at 400 validation bars and 60% at 1,000. With the raised "
        "threshold and 1,000 bars it promoted none of 40.",
    ),
    # contrib/discovery/README.md: the Conditional-v2 paragraph (7 of 10 easy v1
    # worlds, dev seeds 0-9, measured 2026-11-11) and the v2 calibration table
    # (0 of 40 easy worlds, 2026-11-12).
    Figure(
        filename="shortcut-closed.svg",
        title="The benchmark had a shortcut: always betting on a rise passed",
        subtitle="Share of easy worlds where a rule that is always long cleared the "
        "acceptance threshold. Lower is better.",
        rows=(
            Row("First version of the worlds", 70, "7 of 10"),
            Row("Second version, drift cancelled", 0, "0 of 40"),
        ),
        scale=(0, 100),
        note="Easy worlds: the planted effect is large enough that the planted rule itself "
        "passes in 39 of 40. Source: contrib/discovery/README.md",
        summary="In the first version of the synthetic worlds a rule that is always long "
        "cleared the promotion threshold in 7 of 10 easy worlds. After the planted effect's "
        "drift was cancelled it cleared it in 0 of 40.",
    ),
    # contrib/replay/README.md, the paragraph on why the criterion changed: the
    # first acceptance run, runs 3/4/6, 27 questions, Brier skill score against
    # the training base rate.
    Figure(
        filename="replay-constant-control.svg",
        title="A passing score that carried no directional information",
        subtitle="Brier skill score against the training base rate, 27 questions, 4-hour "
        "horizon. Above zero beats the base rate.",
        rows=(
            Row("The model’s forecasts (passed the criterion)", 0.065, "+0.065"),
            Row("One fixed answer: its own average forecast", 0.076, "+0.076"),
            Row("The model, telling rises from falls", -0.076, "−0.076"),
        ),
        scale=(-0.1, 0.1),
        note="First row’s 90% interval: +0.042 to +0.088. Third row: only the questions where "
        "the price moved. Source: contrib/replay/README.md",
        summary="The model scored +0.065 against the base rate and was judged to have met the "
        "criterion, but a fixed answer equal to its own average forecast scored +0.076, and "
        "its skill at telling up from down was −0.076.",
    ),
)


def main() -> None:
    for figure in FIGURES:
        (HERE / figure.filename).write_text(render(figure), encoding="utf-8", newline="\n")
        print(f"wrote {figure.filename}")


if __name__ == "__main__":
    main()
