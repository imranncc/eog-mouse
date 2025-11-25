"""Render a local diagnostic from two independent, invented voltage series."""
from mapping import Axis


def series(rows, polarity):
    if type(polarity) is not int or polarity not in (-1, 1):
        raise ValueError("expected a sign")
    result = []
    last = -1
    for ms, v in rows:
        if type(ms) is not int or not last < ms <= 86400000 or len(result) >= 10000:
            raise ValueError("invalid time or length")
        Axis().condition(v)
        if abs(v) > 4:
            raise ValueError("outside the displayed range")
        if not result:
            origin = ms
        result.append(((ms - origin) / 1000, v * polarity))
        last = ms
    if len(result) < 2:
        raise ValueError("need two samples")
    return result


def panels(horizontal, vertical):
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 430">',
           '<rect width="800" height="430" fill="#10202e"/>',
           '<g fill="#f7fafc" font-family="sans-serif" font-size="15">']
    for center, label, color, values in [
        (114, "Horizontal · sign reversed", "#72edc1", series(horizontal, -1)),
        (319, "Vertical · recorded sign", "#a8b1ff", series(vertical, 1))
    ]:
        end = values[-1][0]
        svg.append(f'<text x="74" y="{center-81}">{label} / synthetic</text>')
        for v in (4, 0, -4):
            y = center - v * 15
            svg.append(f'<path d="M74 {y}H762" stroke="#385166"/>')
            svg.append(f'<text x="24" y="{y+4}">{v} V</text>')
        points = " ".join(f"{74+688*t/end:.2f},{center-15*v:.2f}" for t, v in values)
        svg.append(f'<polyline points="{points}" stroke="{color}" stroke-width="3" fill="none"/>')
        svg.append(f'<text x="74" y="{center+87}">0 s</text>')
        svg.append(f'<text x="762" y="{center+87}" text-anchor="end">{end:g} s</text>')
    return "".join(svg) + "</g></svg>"


if __name__ == "__main__":
    x = [(800,0),(900,.2),(960,3),(1030,-1),(1100,0),(1250,.1),(1400,0)]
    y = [(50,0),(150,.1),(190,2),(290,-.5),(460,0)]
    print(panels(x, y))
