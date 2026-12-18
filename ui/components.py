"""HTML pieces used on more than one screen: grade number, 0-20 scale, effect bars."""

from html import escape

from ui.common import fmt_signed

# Colour zones of the 0-20 scale (DESIGN_SPEC.md, section 6).
# Borders are at x.5 because the grade on the screen is rounded.
ZONES = [
    (0, 9.5, "#F2B8B8"),
    (9.5, 11.5, "#FCE3A7"),
    (11.5, 13.5, "#E3F1C9"),
    (13.5, 15.5, "#C9EBA8"),
    (15.5, 20, "#9FE870"),
]


def pct(grade):
    return max(0.0, min(100.0, grade / 20 * 100))


def counting_number(value):
    """A whole number that counts up from 0 (CSS). Screen readers get the real number.

    The box is as wide as the final number, so the text next to it does not move
    while the number grows from one digit to two.
    """
    digits = len(str(value))
    return (f'<span class="sr-only">{value}</span>'
            f'<span class="count" style="--target:{value};min-width:{digits}ch" aria-hidden="true"></span>')


def grade_scale(prediction, low=None, high=None, zone_labels=None, end_labels=None):
    """Coloured 0-20 bar with a marker; optional dashed likely-range box."""
    parts = ['<div class="gscale"><div class="gscale-bar">']
    for index, (start, end, colour) in enumerate(ZONES):
        parts.append(f'<div class="gscale-zone" style="--i:{index};left:{pct(start):.2f}%;'
                     f'width:{min(pct(end) - pct(start) + 0.4, 100 - pct(start)):.2f}%;background:{colour}"></div>')
    if low is not None and high is not None:
        parts.append(f'<div class="gscale-range" style="left:{pct(low):.2f}%;'
                     f'width:{max(pct(high) - pct(low), 2):.2f}%"></div>')
    parts.append(f'<div class="gscale-marker" style="left:{pct(prediction):.2f}%"></div></div>')

    if zone_labels:
        parts.append('<div class="gscale-labels">')
        for (start, end, _), label in zip(ZONES, zone_labels):
            centre = (pct(start) + pct(end)) / 2
            parts.append(f'<span style="left:{centre:.2f}%">{escape(label)}</span>')
        parts.append("</div>")
    if end_labels:
        left, middle, right = end_labels
        parts.append(f'<div class="gscale-ends"><span>{escape(left)}</span>'
                     f'<span style="left:{pct(9.5):.2f}%">{escape(middle)}</span>'
                     f'<span>{escape(right)}</span></div>')
    parts.append("</div>")
    return "".join(parts)


def effect_bars(items):
    """Horizontal bars from the centre: right = raises the grade, left = lowers it."""
    biggest = max((abs(item["value"]) for item in items), default=0) or 1
    rows = []
    for index, item in enumerate(items):
        value = item["value"]
        width = max(abs(value) / biggest * 50, 1.5)
        side = "plus" if value >= 0 else "minus"
        left = 50 if value >= 0 else 50 - width
        rows.append(
            f'<div class="eff-row" style="--i:{index}">'
            f'<div class="eff-label"><b>{escape(item["label"])}</b> '
            f'<span>{escape(item["detail"])}</span></div>'
            f'<div class="eff-track"><div class="eff-bar {side}" '
            f'style="--i:{index};left:{left:.2f}%;width:{width:.2f}%"></div></div>'
            f'<div class="eff-val {side}">{fmt_signed(value)}</div></div>'
        )
    return "".join(rows)
