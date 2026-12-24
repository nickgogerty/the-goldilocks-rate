"""Draws the six chapter figures as SVG from the files in data/. Standard library only."""
import csv
import math
from pathlib import Path

HERE = Path(__file__).parent
INK, RED, BLUE, MID, GRID, BAND = "#141414", "#d6180b", "#1f4e79", "#555555", "#dcdcdc", "#f3d9d6"
W = 480


class Fig:
    def __init__(self, height, title, desc):
        self.h, self.title, self.desc, self.parts = height, title, desc, []

    def line(self, x1, y1, x2, y2, c=INK, w=1.0, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"{d}/>')

    def path(self, pts, c=INK, w=2.2, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        p = "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        self.parts.append(f'<path d="{p}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{d}/>')

    def rect(self, x, y, w, h, c):
        self.parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}"/>')

    def dot(self, x, y, r=4, c=INK, hollow=False):
        style = f'fill="#fff" stroke="{c}" stroke-width="1.6"' if hollow else f'fill="{c}"'
        self.parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" {style}/>')

    def text(self, x, y, s, c=INK, size=11.5, anchor="start", bold=False):
        b = ' font-weight="600"' if bold else ""
        self.parts.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{c}" font-size="{size}" text-anchor="{anchor}"{b} paint-order="stroke" stroke="#fff" stroke-width="3">{s}</text>')

    def save(self, name):
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {self.h}" role="img" '
               f'aria-label="{self.title}. {self.desc}" font-family="Inter, Helvetica, Arial, sans-serif">'
               f'<rect width="{W}" height="{self.h}" fill="#fff"/>' + "".join(self.parts) + "</svg>")
        (HERE / "figures" / f"{name}.svg").write_text(svg)


def scale(d0, d1, r0, r1):
    return lambda v: r0 + (v - d0) / (d1 - d0) * (r1 - r0)


def read(name):
    with open(HERE / "data" / name) as f:
        return list(csv.DictReader(f))


def fig1():
    f = Fig(270, "New Zealand inflation 1970 to 2025", "Inflation averaged 12% before 1988 and about 2% from 1992 to 2019.")
    x, y = scale(1970, 2025, 34, 466), scale(0, 20, 236, 20)
    for a, b, lo, hi in ((1990, 1996, 0, 2), (1996, 2002, 0, 3), (2002, 2025, 1, 3)):
        f.rect(x(a), y(hi), x(b) - x(a), y(lo) - y(hi), BAND)
    for v in (5, 10, 15, 20):
        f.line(34, y(v), 466, y(v), GRID)
        f.text(28, y(v) + 4, f"{v}%" if v == 20 else v, anchor="end")
    f.line(34, y(0), 466, y(0), INK, 1.2)
    f.text(28, y(0) + 4, "0", anchor="end")
    f.path([(x(int(r["year"])), y(float(r["inflation"]))) for r in read("nz_cpi.csv")], INK, 2.2)
    for v in (1970, 1980, 1990, 2000, 2010, 2020):
        f.text(x(v), 256, v, anchor="middle")
    f.line(x(1988), y(6.38), x(1988), y(16.6), RED, 1.2)
    f.dot(x(1988), y(6.38), 4, RED)
    f.text(x(1988) + 7, y(16.6) + 4, "April 1988", RED, bold=True)
    f.text(x(1988) + 7, y(16.6) + 19, "Douglas says “0 to 1”", RED)
    f.text(x(2003), y(6.4), "Target band", RED, bold=True)
    f.save("fig1")


def fig2():
    rows = read("targets_growth.csv")
    f = Fig(250, "Inflation targets of 48 economies", "Rich economies cluster at 2%; emerging economies spread from 2% to 8%.")
    x = scale(2, 8, 40, 456)
    step = 12.5
    for group, base, label, c in (("AE", 102, "13 rich economies", RED), ("EM", 212, "35 emerging economies", INK)):
        counts = {}
        for r in rows:
            if r["group"] == group:
                counts[float(r["target"])] = counts.get(float(r["target"]), 0) + 1
        for t, n in counts.items():
            for i in range(n):
                f.dot(x(t) + (0 if n <= 6 else (i % 2) * step - step / 2), base - 8 - (i if n <= 6 else i // 2) * step, 5, c)
        f.line(24, base, 466, base, INK, 1.2)
        f.text(466, base - 72, label, c, 12.5, "end", True)
    f.text(x(2.5) + 12, 84, "Australia, Iceland", MID)
    f.text(x(8), 190, "Ghana", MID, anchor="middle")
    for v in range(2, 9):
        f.text(x(v), 230, f"{v}%", anchor="middle")
    f.text(248, 247, "Centre of the inflation target", MID, anchor="middle")
    f.save("fig2")


def fig3():
    f = Fig(280, "How output growth turns into falling costs", "Costs fall faster when output grows faster, but by less than one point per point.")
    x, y = scale(0, 8, 34, 350), scale(0, 5, 232, 18)
    for v in range(1, 6):
        f.line(34, y(v), 350, y(v), GRID)
        f.text(28, y(v) + 4, f"{v}%" if v == 5 else v, anchor="end")
    f.line(34, y(0), 350, y(0), INK, 1.2)
    f.text(28, y(0) + 4, "0", anchor="end")
    f.line(x(0), y(0), x(5), y(5), MID, 1.2, "5 4")
    f.text(x(3.75), y(4.35), "one for one", MID, anchor="end")

    def fall(growth, rate):
        return (1 - math.exp(math.log2(1 + growth / 100) * math.log(1 - rate))) * 100

    for rate, c in ((0.3, MID), (0.2, INK), (0.1, MID)):
        f.path([(x(g / 5), y(fall(g / 5, rate))) for g in range(41)], c, 2.6 if rate == 0.2 else 1.6)
        yy = y(fall(8, rate))
        f.text(358, yy + 3, f"{rate:.0%} per doubling", c, bold=rate == 0.2)
        if rate == 0.2:
            f.text(358, yy + 18, "(like solar panels)", c)
    g = (2 ** (math.log(0.98) / math.log(0.8)) - 1) * 100
    for gx in (2, g):
        f.dot(x(gx), y(fall(gx, 0.2)), 5, RED)
    for v in (0, 2, 4, 6, 8):
        f.text(x(v), 250, f"{v}%" if v == 8 else v, anchor="middle")
    f.text(192, 270, "Steady growth in output, per year", MID, anchor="middle")
    f.save("fig3")


def fig4():
    f = Fig(270, "Weight of a fixed payment over 30 years", "Deflation of 2% makes the last payment 83% heavier; inflation of 2% makes it 45% lighter.")
    x, y = scale(0, 30, 34, 340), scale(0, 200, 232, 18)
    for v in (50, 100, 150, 200):
        f.line(34, y(v), 340, y(v), GRID)
        f.text(28, y(v) + 4, v, anchor="end")
    f.line(34, y(0), 340, y(0), INK, 1.2)
    f.text(28, y(0) + 4, "0", anchor="end")
    for p, c, w, a, b in ((-2, RED, 2.8, "183", "prices fall 2% a year"), (0, MID, 1.6, "100", "prices flat"),
                          (2, INK, 2.8, "55", "prices rise 2%"), (4, MID, 1.6, "31", "prices rise 4%")):
        f.path([(x(t), y(100 * (1 + p / 100) ** -t)) for t in range(31)], c, w)
        yy = y(100 * (1 + p / 100) ** -30)
        f.text(346, yy + 4, a, c, 12.5, bold=True)
        f.text(372, yy + 4, b, c, 10.5)
    for v in (0, 10, 20, 30):
        f.text(x(v), 250, f"{v} years" if v == 30 else v, anchor="middle")
    f.save("fig4")


def fig5():
    f = Fig(215, "The rule, an illustration", "The target is flat at a positive floor when potential growth is low, then rises more slowly than growth.")
    left, right, base, floor, bend = 34, 330, 178, 122, 150
    f.line(left, base, right, base, INK, 1.2)
    f.text(left - 6, base + 4, "0", anchor="end")
    f.line(left, base, left + 160, base - 160, MID, 1.2, "5 4")
    f.text(left + 134, 34, "matching growth", MID, anchor="end")
    f.path([(left, floor), (bend, floor), (right, floor - 58)], RED, 2.8)
    f.text(right + 8, floor - 62, "the target", RED, bold=True)
    f.text(right + 8, floor - 46, "leans with growth", MID)
    f.line(bend, floor, right, floor, GRID)
    f.text(right + 8, floor + 4, "floor, above zero", INK, bold=True)
    f.text((left + right) / 2, 204, "Potential growth: low to high", MID, anchor="middle")
    f.save("fig5")


def fig6():
    f = Fig(290, "The Goldilocks hill, an illustration", "Trade is highest at a low positive inflation rate and falls away on both sides.")
    x = scale(-4, 14, 30, 460)
    peak = 2.0

    def hill(p, tail):
        if p <= peak:
            return 60 + 9.5 * (peak - p) ** 1.55
        return 60 + 1.9 * (p - peak) ** tail

    f.rect(x(1), 44, x(3) - x(1), 196, BAND)
    f.path([(x(p / 10), hill(p / 10, 1.35)) for p in range(-40, 141)], INK, 2.8)
    f.path([(x(p / 10), 60 + 1.9 * (p / 10 - peak) ** 1.35 + (1.55 * (p / 10 - 5) ** 2.1)) for p in range(50, 140) if 60 + 1.9 * (p / 10 - peak) ** 1.35 + 1.55 * (p / 10 - 5) ** 2.1 < 236], RED, 2.4, "6 4")
    f.line(30, 240, 460, 240, INK, 1.2)
    f.text(x(2), 34, "Goldilocks rate", RED, 12.5, "middle", True)
    f.text(x(-3.6), 60, "Falling prices", INK, 12, bold=True)
    f.text(x(-3.6), 75, "people wait", MID)
    f.text(x(-3.6), 90, "debts grow", MID)
    f.text(460, 72, "People still trust the target", INK, 11.5, "end", True)
    f.text(x(7.6), 178, "Trust in the", RED, 11.5, "end", True)
    f.text(x(7.6), 193, "target has gone", RED, 11.5, "end", True)
    for p, s in ((-4, "Deflation"), (0, "0"), (2, "Low"), (14, "High inflation")):
        f.text(x(p), 258, s, anchor="start" if p == -4 else "end" if p == 14 else "middle")
    f.text(245, 280, "Height shows useful trade. Drawn by hand to show the idea, not measured.", MID, 11, "middle")
    f.save("fig6")


def fig7():
    rows = [r for r in read("targets_growth.csv") if r["potential_growth"]]
    f = Fig(350, "Inflation target against potential growth", "Targets rise by about half a point for each point of potential growth.")
    x, y = scale(0, 9, 34, 466), scale(1, 8.5, 306, 20)
    for v in range(2, 9):
        f.line(34, y(v), 466, y(v), GRID)
        f.text(28, y(v) + 4, f"{v}%" if v == 8 else v, anchor="end")
    f.line(34, y(1), 466, y(1), INK, 1.2)
    f.text(28, y(1) + 4, "1", anchor="end")
    f.line(x(1), y(1), x(8.5), y(8.5), MID, 1.2, "5 4")
    f.text(x(6.85), y(7.15), "target = potential", MID, anchor="end")
    points = [(float(r["potential_growth"]), float(r["target"])) for r in rows]
    mg, mt = (sum(p[i] for p in points) / len(points) for i in (0, 1))
    slope = sum((g - mg) * (t - mt) for g, t in points) / sum((g - mg) ** 2 for g, _ in points)
    f.line(x(0), y(mt - slope * mg), x(9), y(mt + slope * (9 - mg)), INK, 1.6)
    f.text(466, y(mt + slope * (9 - mg)) - 10, "actual pattern", INK, anchor="end", bold=True)
    pos = {}
    for r, (g, t) in zip(rows, points):
        pos[r["name"]] = (x(g), y(t))
        f.dot(*pos[r["name"]], 4.2, RED if r["group"] == "AE" else INK, hollow=r["group"] != "AE")
    for n, dx, dy, a in (("India", 8, 4, "start"), ("Japan", 0, -9, "middle"), ("Jamaica", 0, -9, "middle"), ("Ghana", -8, 4, "end"),
                         ("Peru", 8, 4, "start"), ("United States", 0, 18, "middle")):
        f.text(pos[n][0] + dx, pos[n][1] + dy, n, anchor=a)
    f.dot(x(0.35), y(7.6) - 4, 4.2, RED)
    f.text(x(0.35) + 9, y(7.6), "Rich", RED, bold=True)
    f.dot(x(0.35), y(7.1) - 4, 4.2, INK, True)
    f.text(x(0.35) + 9, y(7.1), "Emerging", INK, bold=True)
    for v in (0, 2, 4, 6, 8):
        f.text(x(v), 324, f"{v}%", anchor="middle")
    f.text(250, 344, "Potential growth, per year", MID, anchor="middle")
    f.save("fig7")


if __name__ == "__main__":
    for draw in (fig1, fig2, fig3, fig4, fig5, fig6, fig7):
        draw()
