"""Offline screen-space drawing. No GUI or plotting dependencies."""
from run import load, replay


def draw(frames, width=320, height=180):
    points = list(frames)
    if not points:
        raise ValueError("nothing to draw")
    if any(type(n) is not int or not 1 <= n <= 16384 for n in (width,height)):
        raise ValueError("invalid screen")
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">',
           '<title>Cursor position in pixels, Y down</title>',
           '<rect width="100%" height="100%" fill="#0e1922"/>']
    for key, color in (("legacy","#ffbc73"), ("point","#72edc1")):
        trail = []
        for frame in points:
            x,y = getattr(frame,key)
            if type(x) is not int or type(y) is not int or not (0 <= x < width and 0 <= y < height):
                raise ValueError("point outside drawing")
            trail.append(f"{x},{y}")
        coordinates = " ".join(trail)
        svg.append(f'<polyline points="{coordinates}" fill="none" stroke="{color}"/>')
        svg.append(f'<circle cx="{x}" cy="{y}" r="2" fill="{color}"/>')
    sx, sy = points[0].point
    svg.append(f'<circle cx="{sx}" cy="{sy}" r="3" stroke="white" fill="none"/>')
    return "".join(svg)+"</svg>"


if __name__ == "__main__":
    print(draw(replay(load("examples/loop.csv"))))
