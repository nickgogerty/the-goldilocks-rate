#!/usr/bin/env python3
"""Draw every figure in The Goldilocks Rate as a vector PDF.

Usage: python3 make_figures.py [name ...]     (default: all figures)
Needs: matplotlib, numpy, and the TeX Gyre Heros fonts.
Data:  data/*.csv. Figures marked "schematic" in the book use no data.

Style: black, white and gray only, so every figure prints on any machine.
Meaning is carried by labels, position, line style and hatching, never by
a shade alone. Figures are drawn at the width of the text block, so 8.5 pt
here is 8.5 pt on the page.
"""
import csv
import subprocess
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"

INK, GREY, LIGHT, PALE = "#111111", "#5a5a5a", "#d4d4d4", "#efefef"
MID, SOFT = "#a6a6a6", "#c9c9c9"  # quiet bars; fills that carry black text
DASH = (0, (4, 2))
WIDTH = 5.55  # inches, the width of the text block


def load_fonts():
    for style in ("regular", "bold", "italic"):
        name = f"texgyreheros-{style}.otf"
        found = subprocess.run(["kpsewhich", name], capture_output=True, text=True).stdout.strip()
        if not found:
            sys.exit(f"Font not found: {name}")
        font_manager.fontManager.addfont(found)


def setup():
    load_fonts()
    plt.rcParams.update({
        "font.family": "TeX Gyre Heros", "font.size": 8.5,
        "text.color": INK, "axes.labelcolor": GREY, "axes.edgecolor": INK,
        "xtick.color": INK, "ytick.color": INK,
        "xtick.major.size": 0, "ytick.major.size": 0,
        "xtick.minor.size": 0, "ytick.minor.size": 0,
        "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
        "axes.linewidth": 0.8, "hatch.linewidth": 0.6, "hatch.color": GREY, "grid.color": LIGHT, "grid.linewidth": 0.6,
        "axes.axisbelow": True, "lines.solid_capstyle": "round",
    })


def read(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def chart(height, left=0.07, right=0.98, bottom=0.14, top=0.96):
    f, a = plt.subplots(figsize=(WIDTH, height))
    f.subplots_adjust(left=left, right=right, bottom=bottom, top=top)
    a.grid(axis="y")
    return f, a


def canvas(height):
    """A blank drawing surface measured in inches."""
    f = plt.figure(figsize=(WIDTH, height))
    a = f.add_axes([0, 0, 1, 1])
    a.set(xlim=(0, WIDTH), ylim=(0, height))
    a.axis("off")
    return f, a


def bold(a, x, y, s, **k):
    return a.text(x, y, s, fontweight="bold", **k)


def dot(a, x, y, color=INK, size=6, **k):
    a.plot(x, y, "o", ms=size, color=color, mec=k.pop("mec", "white"), mew=k.pop("mew", 1), **k)


def arrow(a, p, q, color=INK, width=1.0, curve=0.0, style="-|>", scale=9):
    a.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=scale, color=color,
                                lw=width, shrinkA=0, shrinkB=0,
                                connectionstyle=f"arc3,rad={curve}"))


# ---------------------------------------------------------------- Part I

def f01_surplus():
    f, a = canvas(1.55)
    x = lambda v: 0.45 + v * 1.32
    y = 0.62
    a.add_patch(Rectangle((x(0.5), y - 0.09), x(3) - x(0.5), 0.18, color=SOFT, lw=0))
    a.plot([x(0), x(3.5)], [y, y], color=INK, lw=0.8)
    for v in range(4):
        a.plot([x(v)] * 2, [y - 0.04, y + 0.04], color=INK, lw=0.8)
        a.text(x(v), y - 0.3, str(v), ha="center")
    a.text(x(3.5), y - 0.3, "loaves", ha="center", color=GREY)
    for v, name, line in [(0.5, "Alice", "would accept ½"), (3, "Bob", "would pay 3")]:
        dot(a, x(v), y, size=7)
        bold(a, x(v), y + 0.38, name, ha="center")
        a.text(x(v), y + 0.21, line, ha="center", color=GREY)
    dot(a, x(1), y, "white", 7, mec=INK, mew=1.4)
    a.text(x(1) + 0.28, y + 0.62, "Price: 1 loaf", ha="center", fontweight="bold")
    a.plot([x(1)] * 2, [y + 0.07, y + 0.57], color=INK, lw=0.7)
    a.text(x(0.75), 0.07, "Alice gains ½", ha="center", fontsize=8, color=GREY)
    a.text(x(2), 0.07, "Bob gains 2", ha="center", fontsize=8, color=GREY)
    return f


def f01_payments():
    f, a = canvas(2.55)
    big, y = 2.3, 0.12
    small = big * (112 / 2000) ** 0.5
    a.add_patch(Rectangle((0.05, y), big, big, color=LIGHT, lw=0))
    a.add_patch(Rectangle((0.05, y), small, small, color=INK, lw=0))
    bold(a, 2.65, 2.18, "\\$2,000 trillion", fontsize=13)
    a.text(2.65, 1.98, "payments in a year", color=GREY)
    a.plot([0.05 + small, 2.6], [y + small / 2] * 2, color=INK, lw=0.7)
    bold(a, 2.65, 0.4, "\\$112 trillion", fontsize=13)
    a.text(2.65, 0.2, "world output in a year", color=GREY)
    return f


def f02_triple():
    f, a = canvas(2.75)
    cx, r = WIDTH / 2, 0.78
    pts = [(cx, 1.78), (cx - 0.52, 0.92), (cx + 0.52, 0.92)]
    for p in pts:
        a.add_patch(Circle(p, r, fc=INK, alpha=0.07, lw=0))
    # the overlap of all three
    xs, ys = np.meshgrid(np.linspace(cx - 1, cx + 1, 500), np.linspace(0, 2.6, 500))
    inside = np.min([r**2 - (xs - px) ** 2 - (ys - py) ** 2 for px, py in pts], axis=0)
    a.contourf(xs, ys, inside, levels=[0, 9], colors=[SOFT])
    for p in pts:
        a.add_patch(Circle(p, r, fc="none", ec=INK, lw=1.1))
    bold(a, cx, 1.17, "Trade", ha="center", va="center", fontsize=8)
    bold(a, cx, 2.2, "Person", ha="center")
    a.text(cx + 0.95, 2.2, "has what you want,\nwants what you have", color=GREY, va="center")
    bold(a, cx - 0.78, 0.72, "Time", ha="center")
    a.text(cx - 1.45, 0.72, "both ready now", color=GREY, ha="right", va="center")
    bold(a, cx + 0.8, 0.72, "Value", ha="center")
    a.text(cx + 1.45, 0.72, "both agree\nhow much", color=GREY, va="center")
    return f


def f02_links():
    f, a = canvas(2.55)
    t = np.linspace(0, 2 * np.pi, 13)[:-1] + np.pi / 12
    for cx, star in [(1.35, False), (4.2, True)]:
        p = np.c_[cx + 0.92 * np.cos(t), 1.48 + 0.92 * np.sin(t)]
        if star:
            for q in p:
                a.plot([cx, q[0]], [1.48, q[1]], color=INK, lw=1)
            dot(a, cx, 1.48, SOFT, 22, mec=INK, mew=1)
            a.text(cx, 1.48, "money", ha="center", va="center", fontsize=6.5, fontweight="bold")
        else:
            for i in range(12):
                for j in range(i):
                    a.plot(*zip(p[i], p[j]), color=GREY, lw=0.45)
        for q in p:
            dot(a, *q, size=7)
        bold(a, cx, 0.24, "12 links" if star else "66 pairs", ha="center", fontsize=11)
        a.text(cx, 0.06, "one shared money" if star else "barter", ha="center", color=GREY)
    return f


def f03_media():
    f, a = canvas(2.75)
    x = lambda year: 1.55 + (year + 3000) / 5026 * 3.8
    rows = [("Grain, cattle", -3000, "before 3000 BC"), ("Silver by weight", -2500, "c. 2500 BC"),
            ("Cowrie shells", -1000, "c. 1000 BC, disputed"), ("Coins", -630, "c. 630 BC"),
            ("Paper", 1000, "c. 1000"), ("Electronic", 1970, "1970s"), ("Blockchain", 2009, "2009")]
    for i, (name, start, label) in enumerate(rows):
        y = 2.52 - i * 0.32
        a.text(1.42, y, name, ha="right", va="center", fontweight="bold")
        a.add_patch(Rectangle((x(start), y - 0.075), max(x(2026) - x(start), 0.03), 0.15,
                              color=INK, lw=0))
        inside = start < 0
        a.text(x(start) + (0.06 if inside else -0.06), y, label, fontsize=7.5, va="center",
               color="white" if inside else GREY, ha="left" if inside else "right")
    a.plot([x(-3000), x(2026)], [0.3, 0.3], color=INK, lw=0.8)
    for year, s in [(-3000, "3000 BC"), (-2000, "2000 BC"), (-1000, "1000 BC"), (1, "AD 1"),
                    (1000, "1000"), (2000, "2000")]:
        a.plot([x(year)] * 2, [0.26, 0.3], color=INK, lw=0.8)
        a.text(x(year), 0.12, s, ha="center", va="center", color=GREY, fontsize=7.5)
    return f


def f04_states():
    f, a = canvas(1.85)
    left, right, y, h = 0.05, WIDTH - 0.05, 0.98, 0.3
    stops = [(0, MID), (0.22, MID), (0.42, "#ffffff"), (0.58, "#ffffff"), (0.78, INK), (1, INK)]
    cmap = matplotlib.colors.LinearSegmentedColormap.from_list("states", stops)
    a.imshow(np.linspace(0, 1, 600)[None], extent=(left, right, y, y + h), cmap=cmap, aspect="auto")
    a.add_patch(Rectangle((left, y), right - left, h, fc="none", ec=INK, lw=0.8))
    a.set(xlim=(0, WIDTH), ylim=(0, 1.85))
    for x, ha, name, expect, act in [
            (left, "left", "Asset", "“It will be worth more”", "People hold it"),
            (WIDTH / 2, "center", "Currency", "“It will be worth about the same”", "People use it"),
            (right, "right", "Wasting", "“It will be worth far less”", "People flee it")]:
        bold(a, x, 1.45, name, ha=ha, fontsize=11)
        a.text(x, 0.76, expect, ha=ha, fontsize=8)
        a.text(x, 0.56, act, ha=ha, color=GREY)
    arrow(a, (left, 0.3), (right, 0.3), GREY, 0.8)
    a.text(WIDTH / 2, 0.1, "Expected loss of value", ha="center", color=GREY)
    return f


def f04_japan():
    d = [(int(r["year"]), float(r["inflation"])) for r in read("japan_cpi.csv") if int(r["year"]) >= 1980]
    f, a = chart(2.5)
    for y, v in d:
        a.bar(y, v, width=0.72, color=INK if v < 0 else SOFT, lw=0)
    a.axhline(0, color=INK, lw=0.8)
    a.spines["bottom"].set_visible(False)
    a.set_yticks([-2, 0, 2, 4, 6, 8], ["−2", "0", "2", "4", "6", "8%"])
    a.set(xlim=(1979.2, d[-1][0] + 0.8), ylim=(-2.1, 8.4))
    a.set_xticks(range(1980, 2021, 10))
    a.text(2005, 2.25, "Falling prices in most years", ha="center", fontweight="bold")
    return f


def f05_protocol():
    f, a = canvas(2.2)
    media = ["Gold coin", "Paper", "Bank ledger", "Blockchain"]
    rows = [("Dollar", [1, 1, 1, 1], ["until 1933", "banknotes", "deposits", "stablecoins"]),
            ("Pound", [1, 1, 1, 0], ["sovereigns", "banknotes", "deposits", ""]),
            ("Yuan", [0, 1, 1, 0], ["", "banknotes", "deposits", ""]),
            ("Bitcoin", [0, 0, 0, 1], ["", "", "", "bitcoin"])]
    x0, w, h = 0.95, 1.15, 0.36
    a.text(x0 + 2 * w, 2.0, "Medium", ha="center", color=GREY)
    a.text(0.05, 1.7, "Protocol", color=GREY)
    for j, m in enumerate(media):
        bold(a, x0 + (j + 0.5) * w, 1.7, m, ha="center")
    for i, (name, on, words) in enumerate(rows):
        y = 1.2 - i * (h + 0.03)
        bold(a, 0.05, y + h / 2, name, va="center")
        for j in range(4):
            a.add_patch(Rectangle((x0 + j * w, y), w - 0.03, h, color=SOFT if on[j] else PALE, lw=0))
            a.text(x0 + (j + 0.5) * w - 0.015, y + h / 2, words[j], ha="center", va="center", fontsize=8)
    return f


# ---------------------------------------------------------------- Part II

def f06_scorecard():
    cols = ["Divisible", "Uniform", "Durable", "Portable", "Verifiable", "Little value\nof its own"]
    rows = [("Cattle", 1, 1, 2, 2, 3, 1), ("Salt", 3, 3, 2, 2, 2, 2), ("Cowrie shells", 2, 3, 4, 3, 3, 4),
            ("Silver", 3, 4, 5, 3, 3, 2), ("Gold", 3, 4, 5, 4, 3, 2), ("Paper", 5, 5, 3, 5, 3, 5),
            ("Electronic", 5, 5, 5, 5, 4, 5), ("Blockchain", 5, 5, 5, 5, 5, 5)]
    shade = {1: "#ffffff", 2: "#ececec", 3: "#c9c9c9", 4: "#8f8f8f", 5: "#2b2b2b"}
    f, a = canvas(2.95)
    x0, w, h = 1.05, 0.74, 0.285
    for j, c in enumerate(cols):
        a.text(x0 + (j + 0.5) * w, 2.57, c, ha="center", va="bottom", fontsize=7.8, fontweight="bold")
    for i, r in enumerate(rows):
        y = 2.2 - i * (h + 0.02)
        a.text(0.05, y + h / 2, r[0], va="center", fontweight="bold")
        for j, v in enumerate(r[1:]):
            a.add_patch(Rectangle((x0 + j * w, y), w - 0.02, h, fc=shade[v], ec=LIGHT, lw=0.5))
            a.text(x0 + (j + 0.5) * w - 0.01, y + h / 2, str(v), ha="center", va="center",
                   color="white" if v == 5 else INK)
    return f


def f07_melt():
    f, a = canvas(2.3)
    t = np.linspace(0, 1, 200)
    x = 0.1 + t * 3.75
    metal = 0.55 + 1.35 * t**1.7
    face = np.full_like(t, 1.25)
    a.fill_between(x, face, metal, where=metal >= face, fc=PALE, ec=GREY, hatch="////", lw=0)
    a.plot(x, face, color=INK, lw=1.8)
    a.plot(x, metal, color=GREY, lw=1.8, ls=(0, (4, 2)))
    a.plot([0.1, 3.85], [0.35, 0.35], color=INK, lw=0.8)
    a.text(3.85, 0.17, "time", ha="right", color=GREY)
    bold(a, 3.95, 1.21, "Face value")
    bold(a, 3.95, 1.9, "Value of the metal", color=GREY)
    a.text(0.75, 1.36, "Coins circulate", ha="center")
    cross = 0.1 + 3.75 * (0.7 / 1.35) ** (1 / 1.7)
    a.plot([cross] * 2, [0.35, 1.25], color=INK, lw=0.7, ls=":")
    a.text(cross + 0.08, 0.45, "Coins are hoarded")
    return f


def f08_fx():
    d = [("US dollar", 89.2), ("Euro", 28.9), ("Yen", 16.8), ("Pound", 10.2), ("Yuan", 8.5), ("Swiss franc", 6.4)]
    f, a = canvas(1.85)
    for i, (n, v) in enumerate(d):
        y = 1.62 - i * 0.28
        a.text(0.95, y, n, ha="right", va="center", fontweight="bold" if i == 0 else "normal")
        a.add_patch(Rectangle((1.05, y - 0.09), v / 100 * 4.0, 0.18, color=INK if i == 0 else MID, lw=0))
        a.text(1.05 + v / 100 * 4.0 + 0.07, y, f"{v:.1f}%", va="center", fontweight="bold" if i == 0 else "normal")
    return f


def f08_cash():
    d = read("cash_per_person.csv")
    x, y = np.array([[float(r["ypc"]), float(r["vpc"])] for r in d]).T
    f, a = chart(3.4, left=0.11, right=0.86, bottom=0.14)
    span = np.array([x.min(), x.max()])
    for share, ls, name in [(0.152, ":", "15%"), (0.065, "-", "6.5% of GDP"), (0.024, ":", "2.4%")]:
        a.plot(span, span * share, color=GREY, lw=1, ls=ls)
        a.text(span[1] * 1.12, span[1] * share, name, va="center", fontsize=7.8, color=GREY,
               fontweight="bold" if ls == "-" else "normal")
    a.plot(x, y, "o", ms=5, color=MID, mec="white", mew=0.7)
    for name, dx, dy, ha in [("Japan", -7, 5, "right"), ("Nigeria", 7, -4, "left"), ("Sweden", 0, -12, "center"),
                             ("China", -7, 3, "right"), ("India", -7, 3, "right"), ("Euroland", -7, 5, "right")]:
        r = next(r for r in d if r["country"] == name)
        p = float(r["ypc"]), float(r["vpc"])
        dot(a, *p, INK, 6.5)
        a.annotate("Euro area" if name == "Euroland" else name, p, xytext=(dx, dy),
                   textcoords="offset points", ha=ha)
    a.set_xscale("log"); a.set_yscale("log")
    a.set_xticks([300, 1000, 3000, 10000, 30000, 100000], ["\\$300", "\\$1,000", "\\$3,000", "\\$10,000", "\\$30,000", "\\$100,000"])
    a.set_yticks([10, 100, 1000, 10000], ["\\$10", "\\$100", "\\$1,000", "\\$10,000"])
    a.minorticks_off()
    a.set_xlabel("GDP per person")
    a.set_ylim(6, 20000)
    a.text(0.0, 0.97, "Cash per person", transform=a.transAxes, color=GREY, va="top",
           bbox=dict(fc="white", ec="none", pad=1.5))
    return f


# ---------------------------------------------------------------- Part III

def f09_doubling():
    d = [("Hungary", "July 1946", 15.0, "15 hours"), ("Zimbabwe", "Nov 2008", 24.7, "25 hours"),
         ("Germany", "Oct 1923", 3.70 * 24, "3.7 days"), ("Venezuela", "2018", 17.9 * 24, "18 days"),
         ("Brazil", "Mar 1990", 35.1 * 24, "35 days")]
    f, a = canvas(2.1)
    x = lambda h: 1.55 + np.log10(h / 10) / 2 * 3.3
    for h, s in [(10, "10 hours"), (100, "100 hours"), (1000, "1,000 hours")]:
        a.plot([x(h)] * 2, [0.32, 2.05], color=LIGHT, lw=0.6)
        a.text(x(h), 0.14, s, ha="center", color=GREY, fontsize=8)
    for i, (n, when, h, s) in enumerate(d):
        y = 1.88 - i * 0.34
        bold(a, 0.05, y, n, va="center")
        a.text(0.78, y, when, va="center", color=GREY, fontsize=7.8)
        dot(a, x(h), y, INK, 8)
        a.text(x(h) + 0.11, y, s, va="center", bbox=dict(fc="white", ec="none", pad=1))
    return f


def f09_brazil():
    d = [(int(r["year"]), float(r["inflation"])) for r in read("brazil_cpi.csv")]
    f, a = chart(2.6, left=0.1)
    x, y = zip(*d)
    a.plot(x, y, color=INK, lw=1.8)
    a.set_yscale("log")
    a.set_yticks([1, 10, 100, 1000], ["1%", "10%", "100%", "1,000%"])
    a.minorticks_off()
    a.set(ylim=(1, 6000), xlim=(1980.5, x[-1] + 0.5))
    a.set_xticks(range(1985, 2026, 5))
    a.axvline(1994.5, ymax=0.9, color=INK, lw=1, ls=DASH)
    bold(a, 1995, 2300, "July 1994: the real", va="center")
    peak = max(d, key=lambda r: r[1])
    dot(a, *peak, size=6)
    a.text(peak[0] - 0.6, peak[1] * 1.25, f"{peak[0]}: {peak[1]:,.0f}%", ha="right", va="center")
    return f


def f10_endings():
    f, a = canvas(1.15)
    d = [("New name or unit", 35, INK), ("Inflation", 20, GREY), ("Everything else", 45, LIGHT)]
    x, scale = 0.05, (WIDTH - 0.1) / 100
    for name, v, c in d:
        a.add_patch(Rectangle((x, 0.42), v * scale - 0.025, 0.34, color=c, lw=0))
        bold(a, x, 0.86, f"{v}%", fontsize=11)
        a.text(x, 0.22, name)
        x += v * scale
    a.text(WIDTH - 0.07, 0.05, "break-up, end of empire, union, dollarization", ha="right", color=GREY, fontsize=7.8)
    return f


def f12_loan():
    f, a = canvas(1.95)
    w, h = 1.25, 0.42
    for x0, title in [(0.05, "Before"), (2.95, "After lending \\$200,000")]:
        after = x0 > 1
        bold(a, x0, 1.78, title, fontsize=9.5)
        for j, side in enumerate(["The bank owns", "The bank owes"]):
            x = x0 + j * (w + 0.05)
            a.text(x, 1.55, side, color=GREY, fontsize=8)
            a.add_patch(Rectangle((x, 0.55), w, 0.9, color=PALE, lw=0))
            a.text(x + w / 2, 1.0, "loans and\nreserves" if j == 0 else "deposits\nand capital", ha="center", va="center")
            if after:
                a.add_patch(Rectangle((x, 0.08), w, h, color=SOFT, lw=0))
                a.text(x + w / 2, 0.08 + h / 2, "+ loan\n\\$200,000" if j == 0 else "+ deposit\n\\$200,000",
                       ha="center", va="center", fontweight="bold", fontsize=8)
    arrow(a, (2.64, 1.0), (2.91, 1.0))
    return f


def quarters(name, key, value):
    out = []
    for r in read(name):
        y, m = r[key][:4], r[key][5:7]
        if r[value]:
            out.append((int(y) + (int(m) - 1) / 12, float(r[value])))
    return np.array(out).T


def f12_credit():
    x, y = quarters("us_private_debt.csv", "observation_date", "QUSPAM770A")
    keep = x >= 1950
    x, y = x[keep], y[keep]
    f, a = chart(2.6, right=0.93)
    a.plot(x, y, color=INK, lw=1.8)
    a.set(xlim=(1950, 2027), ylim=(0, 190))
    a.set_yticks([0, 50, 100, 150], ["0", "50", "100", "150%"])
    i = int(np.argmax(y))
    dot(a, x[i], y[i], "white", 7, mec=INK)
    bold(a, x[i] - 1, y[i] + 7, f"{y[i]:.0f}% in {int(x[i])}", ha="center")
    dot(a, x[-1], y[-1], size=6)
    bold(a, x[-1] + 0.9, y[-1], f"{int(y[-1] + 0.5)}%", va="center")
    dot(a, x[0], y[0], size=6)
    bold(a, x[0] + 0.6, y[0] + 9, f"{y[0]:.0f}%")
    return f


def f13_cycle():
    f, a = canvas(2.35)
    x = [0.1, 1.0, 1.0, 1.9, 1.9, 2.8, 2.8, 3.7]
    y = [0.45, 0.45, 0.85, 0.85, 1.25, 1.25, 1.65, 1.65]
    a.plot(x, y, color=INK, lw=2)
    arrow(a, (3.85, 1.65), (3.85, 0.47), INK, 2.6, scale=16)
    for px, py, s in [(0.55, 0.45, "Hedge\nborrowers"), (1.45, 0.85, "Confidence\ngrows"),
                      (2.35, 1.25, "Speculative\nborrowers"), (3.25, 1.65, "Ponzi\nborrowers")]:
        a.text(px, py + 0.08, s, ha="center", va="bottom", fontweight="bold" if "borrowers" in s else "normal")
    bold(a, 4.02, 1.35, "Lenders stop")
    a.text(4.02, 1.02, "forced sales,\nfalling prices,\nunpaid debts", color=GREY, va="center", linespacing=1.25)
    a.text(1.9, 0.12, "Up by the stairs: years", ha="center", color=GREY)
    a.text(4.5, 0.12, "Down by the elevator: weeks", ha="center", color=GREY)
    return f


def f13_triangle():
    f, a = canvas(2.6)
    p = {"Bankers": (0.95, 0.5), "The public": (WIDTH - 0.95, 0.5), "Politicians": (WIDTH / 2, 2.35)}
    note = {"Bankers": "want to be rescued", "The public": "wants jobs and safe savings",
            "Politicians": "want to be re-elected"}
    pts = list(p.values())
    a.add_patch(plt.Polygon(pts, fc="none", ec=INK, lw=1.1))
    for name, (x, y) in p.items():
        dot(a, x, y, size=9)
        if name == "Politicians":
            bold(a, x + 0.3, y + 0.02, name, va="center", fontsize=10)
            a.text(x + 0.3, y - 0.17, note[name], color=GREY, va="center")
        else:
            bold(a, x, y - 0.24, name, ha="center", fontsize=10)
            a.text(x, y - 0.42, note[name], ha="center", color=GREY)
    c = (WIDTH / 2, 1.1)
    a.add_patch(Circle(c, 0.42, color=SOFT, lw=0))
    a.text(*c, "Central\nbank", ha="center", va="center", fontweight="bold")
    return f


# ---------------------------------------------------------------- Part IV

def s1_nz():
    d = [(int(r["year"]), float(r["inflation"])) for r in read("nz_cpi.csv")]
    f, a = chart(2.8)
    for x0, x1, lo, hi in [(1990, 1996, 0, 2), (1996, 2002, 0, 3), (2002, d[-1][0], 1, 3)]:
        a.add_patch(Rectangle((x0, lo), x1 - x0, hi - lo, fc=SOFT, lw=0))
    a.plot(*zip(*d), color=INK, lw=1.8)
    a.set(xlim=(1970, d[-1][0] + 0.3), ylim=(-0.4, 20))
    a.spines["bottom"].set_position(("data", 0))
    a.set_yticks([0, 5, 10, 15, 20], ["0", "5", "10", "15", "20%"])
    a.set_xticks(range(1970, 2021, 10))
    v = dict(d)[1988]
    a.plot([1988, 1988], [v, 17], color=INK, lw=0.8)
    dot(a, 1988, v, size=6)
    bold(a, 1988.8, 16.6, "April 1988", va="center")
    a.text(1988.8, 15.1, "Douglas says “0 to 1”", va="center", bbox=dict(fc="white", ec="none", pad=1))
    bold(a, 2008, 6.2, "Target band", ha="center")
    return f


def s2_targets():
    rich = {"Australia", "Canada", "Czech Republic", "Euro area", "Iceland", "Israel", "Japan", "New Zealand",
            "Norway", "South Korea", "Sweden", "United Kingdom", "United States"}
    d = [(r["economy"], float(r["plotted_value"])) for r in read("inflation-targets.csv")]
    assert len(d) == 48 and rich <= {n for n, _ in d}
    f, a = canvas(2.85)
    x = lambda v: 0.3 + (v - 2) * 0.82
    for base, group, title, color in [(1.72, [v for n, v in d if n in rich], "rich economies", INK),
                                      (0.5, [v for n, v in d if n not in rich], "emerging economies", "white")]:
        a.plot([0.05, WIDTH - 0.05], [base, base], color=INK, lw=0.8)
        for v in sorted(set(group)):
            n = group.count(v)
            for i in range(n):
                dx = 0 if n < 6 else (-0.065 if i % 2 == 0 else 0.065)
                row = i if n < 6 else i // 2
                dot(a, x(v) + dx, base + 0.085 + row * 0.135, color, 7, mec=INK, mew=0.7)
        bold(a, WIDTH - 0.05, base + 0.88, f"{len(group)} {title}", ha="right", fontsize=10)
    a.text(x(2.5) + 0.12, 1.86, "Australia, Iceland", va="center", color=GREY)
    a.text(x(8), 0.72, "Ghana", ha="center", color=GREY)
    for v in range(2, 9):
        a.text(x(v), 0.32, f"{v}%", ha="center", va="center")
    a.text(WIDTH / 2, 0.1, "Center of the inflation target", ha="center", va="center", color=GREY)
    return f


def s3_learning():
    g = np.linspace(0, 8, 100)
    fall = lambda rate, growth: 100 * (1 - (1 + growth / 100) ** (np.log(1 - rate) / np.log(2)))
    f, a = chart(2.9, right=0.72, bottom=0.17)
    a.plot([0, 5], [0, 5], color=GREY, lw=1, ls=(0, (4, 3)))
    a.text(3.9, 4.55, "one for one", ha="right", color=GREY)
    for rate, c, lw in [(0.30, GREY, 1.1), (0.20, INK, 2.2), (0.10, GREY, 1.1)]:
        a.plot(g, fall(rate, g), color=c, lw=lw, clip_on=False)
        a.text(8.2, fall(rate, 8), f"{rate:.0%} per doubling", va="center", color=c,
               fontweight="bold" if rate == 0.2 else "normal")
    a.text(8.2, fall(0.2, 8) - 0.32, "(like solar panels)", va="center", color=GREY)
    for v in (2, 6.5):
        dot(a, v, fall(0.2, v), "white", 7, mec=INK)
    a.set(xlim=(0, 8), ylim=(0, 5))
    a.set_yticks(range(6), ["0", "1", "2", "3", "4", "5%"])
    a.set_xticks(range(0, 9, 2), ["0", "2", "4", "6", "8%"])
    a.set_xlabel("Steady growth in output, per year")
    return f


def s4_debt():
    t = np.linspace(0, 30, 200)
    f, a = chart(2.8, right=0.7)
    for infl, c, lw, s, ls in [(-2, INK, 2.2, "prices fall 2%", DASH), (0, GREY, 1.1, "prices flat", "-"),
                               (2, INK, 2.2, "prices rise 2%", "-"), (4, GREY, 1.1, "prices rise 4%", "-")]:
        v = 100 * (1 + infl / 100) ** -t
        a.plot(t, v, color=c, lw=lw, ls=ls, clip_on=False)
        a.text(30.7, v[-1], f"{v[-1]:.0f}", va="center", fontweight="bold", color=c)
        a.text(34, v[-1], s, va="center", color=c)
    a.set(xlim=(0, 30), ylim=(0, 200))
    a.set_yticks([0, 50, 100, 150, 200])
    a.set_xticks([0, 10, 20, 30], ["0", "10", "20", "30 years"])
    return f


def s5_floor():
    f, a = canvas(2.2)
    a.plot([0.25, 4.0], [0.4, 0.4], color=INK, lw=0.8)
    a.text(0.15, 0.4, "0", ha="right", va="center")
    a.plot([0.25, 2.0], [0.4, 2.15], color=GREY, lw=1, ls=(0, (4, 3)))
    a.text(1.68, 1.95, "matching growth", ha="right", color=GREY)
    a.plot([1.75, 4.0], [0.95, 0.95], color=GREY, lw=0.8, ls=":")
    a.plot([0.25, 1.75, 4.0], [0.95, 0.95, 1.7], color=SOFT, lw=7, solid_joinstyle="round")
    a.plot([0.25, 1.75, 4.0], [0.95, 0.95, 1.7], color=INK, lw=1.2)
    bold(a, 4.1, 1.7, "the target")
    a.text(4.1, 1.53, "leans with growth", color=GREY)
    bold(a, 4.1, 0.95, "floor, above zero", va="center")
    a.text(2.1, 0.15, "Potential growth: low to high", ha="center", color=GREY)
    return f


def s6_hill():
    f, a = canvas(2.75)
    base = 0.5
    from_left = np.linspace(0, 1, 100)
    left_x, left_y = 0.15 + 1.75 * from_left, 0.8 + 1.3 * (1 - (1 - from_left) ** 1.9)
    s = np.linspace(0, 1, 100)
    right_x, right_y = 1.9 + 3.5 * s, 2.1 - 0.62 * s**1.35
    a.add_patch(Rectangle((1.6, base), 0.62, 1.72, color=LIGHT, lw=0))
    a.plot(np.r_[left_x, right_x], np.r_[left_y, right_y], color=INK, lw=2)
    u = np.linspace(0, 1, 100)
    start = np.interp(2.75, right_x, right_y)
    a.plot(2.75 + 2.35 * u, start - (start - base - 0.05) * u**1.9, color=INK, lw=2, ls=DASH)
    a.plot([0.15, 5.4], [base, base], color=INK, lw=0.8)
    bold(a, 1.91, 2.45, "Goldilocks rate", ha="center", fontsize=10)
    bold(a, 0.15, 2.25, "Falling prices")
    a.text(0.15, 1.93, "people wait,\ndebts grow", color=GREY)
    bold(a, 5.4, 2.05, "People still trust the target", ha="right")
    bold(a, 3.95, 0.82, "Trust in the\ntarget has gone", ha="center", va="center")
    a.text(0.15, 0.3, "Deflation"); a.text(1.36, 0.3, "0", ha="center")
    a.text(1.91, 0.3, "Low", ha="center"); a.text(5.4, 0.3, "High inflation", ha="right")
    a.text(WIDTH / 2, 0.07, "Height shows useful trade", ha="center", color=GREY)
    return f


def f16_gap():
    d = read("growth_by_gap.csv")
    f, a = canvas(1.6)
    names = ["Under 2 points", "2 to 5 points", "Over 5 points"]
    for i, r in enumerate(d):
        y, v = 1.35 - i * 0.42, float(r["growth"])
        bold(a, 0.05, y + 0.02, names[i])
        a.text(0.05, y - 0.13, f"{r['n']} decades", color=GREY, fontsize=7.5)
        a.add_patch(Rectangle((1.3, y - 0.12), v * 0.8, 0.26, color=INK if i == 0 else MID, lw=0))
        bold(a, 1.3 + v * 0.8 + 0.08, y, f"{v:.1f}%", va="center")
    a.text(1.3, 0.1, "Average growth per year", color=GREY)
    return f


def f16_inflation():
    d = read("growth_by_inflation.csv")
    f, a = chart(2.9, bottom=0.2)
    for i, r in enumerate(d):
        lo, hi, v = float(r["ci_low"]), float(r["ci_high"]), float(r["growth"])
        a.plot([i, i], [lo, hi], color=MID, lw=1.4)
        dot(a, i, v, "white" if i == len(d) - 1 else INK, 7, mec=INK)
    a.axhline(0, color=INK, lw=0.8)
    a.spines["bottom"].set_visible(False)
    a.set_yticks([0, 2, 4, 6], ["0", "2", "4", "6%"])
    a.set(ylim=(-1.2, 6.2), xlim=(-0.5, len(d) - 0.5))
    labels = [f"{float(r['low']):.0f}–{float(r['high']):.0f}" for r in d]
    labels[-1] = "over 40"
    a.set_xticks(range(len(d)), labels)
    a.set_xlabel("Average inflation in the decade, %")
    a.text(0.62, 5.85, "Average growth per year, with 95% confidence interval", color=GREY,
           fontsize=7.8, va="center", bbox=dict(fc="white", ec="none", pad=1), ha="left")
    return f


def s7_growth():
    d = [r for r in read("targets_growth.csv") if r["potential_growth"]]
    g = np.array([float(r["potential_growth"]) for r in d])
    t = np.array([float(r["target"]) for r in d])
    slope, start = np.polyfit(g, t, 1)
    f, a = chart(3.5, bottom=0.14)
    span = np.array([0, 9])
    a.plot(span, span, color=GREY, lw=1, ls=(0, (4, 3)))
    a.plot(span, start + slope * span, color=INK, lw=1.6)
    for r, x, y in zip(d, g, t):
        rich = r["group"] == "AE"
        dot(a, x, y, INK if rich else "white", 6, mec=INK, mew=0.9)
    where = {"India": (7, 0, "left"), "Japan": (0, 8, "center"), "Jamaica": (0, 8, "center"),
             "Ghana": (-7, 0, "right"), "Peru": (0, -9, "center"), "United States": (0, -11, "center"),
             "Brazil": (-3, 9, "right"), "Indonesia": (0, -9, "center"), "South Korea": (4, -9, "left"),
             "South Africa": (-7, -9, "right"), "Uganda": (0, 9, "center")}
    # China sets a yearly goal for consumer prices but is not on the IMF's list of targets.
    a.plot(6.97, 2, "D", ms=6.5, mfc=SOFT, mec=INK, mew=0.9)
    a.annotate("China (yearly goal)", (6.97, 2), xytext=(7, 0), textcoords="offset points", va="center")
    for r, x, y in zip(d, g, t):
        if r["name"] in where:
            dx, dy, ha = where[r["name"]]
            a.annotate(r["name"], (x, y), xytext=(dx, dy), textcoords="offset points", ha=ha, va="center",
                       bbox=dict(fc="white", ec="none", pad=0.5), zorder=1.5)
    bold(a, 8.95, start + slope * 9 + 0.22, "actual pattern", ha="right")
    a.text(6.85, 7.25, "target = potential growth", color=GREY, ha="right",
           bbox=dict(fc="white", ec="none", pad=1))
    dot(a, 0.35, 7.75, INK, 6, mec=INK, mew=0.9); a.text(0.55, 7.75, "Rich", va="center")
    dot(a, 0.35, 7.3, "white", 6, mec=INK, mew=0.9)
    a.text(0.55, 7.3, "Emerging", va="center", bbox=dict(fc="white", ec="none", pad=1))
    a.set(xlim=(0, 9), ylim=(0.8, 8.5))
    a.set_yticks(range(1, 9), [str(i) for i in range(1, 8)] + ["8%"])
    a.set_xticks(range(0, 9, 2), ["0", "2", "4", "6", "8%"])
    a.set_xlabel("Potential growth, per year")
    return f


def f16_us():
    x, y = quarters("us_cpi_12m.csv", "date", "inflation")
    keep = x >= 2000
    x, y = x[keep], y[keep]
    f, a = chart(2.7, right=0.9)
    a.axhline(2, color=SOFT, lw=6, zorder=1)
    a.plot(x, y, color=INK, lw=1.6)
    a.axhline(0, color=INK, lw=0.8)
    a.spines["bottom"].set_visible(False)
    a.set(xlim=(2000, 2027.2), ylim=(-2.6, 10))
    a.set_yticks([-2, 0, 2, 4, 6, 8, 10], ["−2", "0", "2", "4", "6", "8", "10%"])
    a.set_xticks(range(2000, 2026, 5))
    i = int(np.argmax(y))
    dot(a, x[i], y[i], size=6)
    bold(a, x[i] - 0.6, y[i], f"{y[i]:.1f}%, June 2022", ha="right", va="center")
    dot(a, x[-1], y[-1], size=6)
    bold(a, x[-1] + 0.5, y[-1], f"{y[-1]:.1f}%", va="center", clip_on=False)
    a.text(2027.5, 2, "target", va="center", color=GREY)
    return f


# ---------------------------------------------------------------- Second edition

def hbar(a, x, y, w, h=0.2, fc=INK, **k):
    a.add_patch(Rectangle((x, y - h / 2), w, h, fc=fc, lw=k.pop("lw", 0), **k))


def box(a, x, y, w, h, text, fc=PALE, tc=INK, **k):
    a.add_patch(Rectangle((x, y), w, h, fc=fc, ec=k.pop("ec", INK), lw=k.pop("lw", 0.8), **k))
    a.text(x + w / 2, y + h / 2, text, ha="center", va="center", color=tc, linespacing=1.25)


def n01_friction():
    d = [("Roman roads and coins", "100 BC", "moving, checking"), ("Bills of exchange", "1200s", "carrying gold"),
         ("Printed price lists", "1580s", "finding a price"), ("Railroads, steamships", "1830s", "moving"),
         ("Telegraph", "1840s", "finding, agreeing"), ("Shipping container", "1956", "loading"),
         ("Payment cards", "1958", "paying"), ("Internet and smartphones", "1990s on", "finding, checking, paying")]
    f, a = canvas(2.75)
    bold(a, 0.05, 2.55, "When", color=GREY); bold(a, 0.95, 2.55, "What arrived", color=GREY)
    bold(a, 3.05, 2.55, "Which cost it cut", color=GREY)
    a.plot([0.05, WIDTH - 0.05], [2.45] * 2, color=INK, lw=0.8)
    for i, (what, when, cut) in enumerate(d):
        y = 2.27 - i * 0.29
        a.text(0.05, y, when, va="center", color=GREY)
        bold(a, 0.95, y, what, va="center")
        a.text(3.05, y, cut, va="center")
        a.plot([0.05, WIDTH - 0.05], [y - 0.145] * 2, color=LIGHT, lw=0.6)
    return f


def n02_corruption():
    f, a = canvas(1.35)
    for i, (s, v, c) in enumerate([("Extra tax, least corrupt", 4.0, INK), ("Spending on education", 3.0, MID),
                                   ("Spending on health", 1.0, MID)]):
        y = 1.15 - i * 0.36
        a.text(1.75, y, s, ha="right", va="center", fontweight="bold" if i == 0 else "normal")
        hbar(a, 1.85, y, v * 0.72, 0.22, c)
        bold(a, 1.93 + v * 0.72, y, f"{v:.0f}% of GDP", va="center")
    a.text(1.85, 0.08, "Spending: governments of low-income countries", color=GREY)
    return f


def n03_forcing():
    f, a = canvas(2.3)
    c = (WIDTH / 2, 1.15)
    for i, s in enumerate(["Taxes", "Rent", "Mortgage", "Car loan", "Utility bills", "Wages owed"]):
        left = i < 3
        x, y = (0.05 if left else WIDTH - 1.3), 1.8 - (i % 3) * 0.65 - 0.17
        box(a, x, y, 1.25, 0.34, s)
        arrow(a, (x + 1.25 if left else x, y + 0.17), (c[0] - 0.62 if left else c[0] + 0.62, c[1] + (0.17 - (i % 3) * 0.17)), GREY)
    a.add_patch(Circle(c, 0.58, color=INK, lw=0))
    a.text(*c, "One\nprotocol", ha="center", va="center", color="white", fontweight="bold", fontsize=10)
    a.text(c[0], 0.13, "each must be paid in the same unit", ha="center", color=GREY)
    return f


def n04_sender():
    f, a = canvas(2.45)
    rows = [("Works", "Willing to send", "Willing to receive", "-", True, True),
            ("Hoarding", "Will not let go", "Eager", DASH, False, True),
            ("Runaway\ninflation", "Desperate to send", "Refuses", DASH, True, False)]
    a.text(1.95, 2.25, "Sender", ha="center", color=GREY); a.text(4.6, 2.25, "Receiver", ha="center", color=GREY)
    for i, (n, s, r, ls, ok1, ok2) in enumerate(rows):
        y = 1.78 - i * 0.68
        bold(a, 0.05, y, n, va="center")
        box(a, 1.2, y - 0.2, 1.5, 0.4, s, fc="white" if ok1 else INK, tc=INK if ok1 else "white")
        box(a, 3.85, y - 0.2, 1.5, 0.4, r, fc="white" if ok2 else INK, tc=INK if ok2 else "white")
        if ok1 and ok2:
            arrow(a, (2.76, y), (3.79, y), INK, 1.8, scale=13)
        else:
            a.plot([2.8, 3.75], [y, y], color=GREY, lw=1.2, ls=DASH)
            a.plot([3.2, 3.36], [y - 0.09, y + 0.09], color=INK, lw=2.2)
            a.plot([3.2, 3.36], [y + 0.09, y - 0.09], color=INK, lw=2.2)
    a.text(WIDTH / 2, 0.04, "black box: the side that fails", ha="center", color=GREY, fontsize=7.8)
    return f


def n05_periodic():
    d = [("All elements", 118), ("Is it solid?", 105), ("Is it safe to touch?", 55), ("Does it last?", 8),
         ("Scarce, but not too scarce?", 4), ("Workable in a simple furnace?", 2)]
    left = ["", "", "", "", "silver, gold, platinum, palladium", "silver and gold"]
    f, a = canvas(2.15)
    for i, (s, v) in enumerate(d):
        y = 1.98 - i * 0.34
        a.text(1.95, y, s, ha="right", va="center", fontweight="bold" if i == 5 else "normal")
        w = v / 118 * 2.9
        hbar(a, 2.05, y, w, 0.2, INK if i == 5 else MID)
        bold(a, 2.13 + w, y, str(v), va="center")
        a.text(2.36 + w, y, left[i], va="center", color=GREY)
    return f


def n06_life():
    d = [("Life expectancy at birth", "54 years", "79 years", 79 / 53.5), ("Finished high school", "14% of adults", "91%", 91.1 / 13.5),
         ("Real income per person", "\\$10,100", "\\$58,500", 5.79), ("What a dollar buys", "\\$1.00", "3 cents", 0.029)]
    f, a = canvas(1.95)
    bold(a, 2.95, 1.78, "1913", ha="right", color=GREY); bold(a, 4.15, 1.78, "Now", ha="right", color=GREY)
    bold(a, WIDTH - 0.05, 1.78, "Change", ha="right", color=GREY)
    a.plot([0.05, WIDTH - 0.05], [1.66] * 2, color=INK, lw=0.8)
    for i, (n, then, now, r) in enumerate(d):
        y = 1.44 - i * 0.37
        bold(a, 0.05, y, n, va="center")
        a.text(2.95, y, then, ha="right", va="center")
        bold(a, 4.15, y, now, ha="right", va="center", fontsize=10.5)
        a.text(WIDTH - 0.05, y, f"{r:.1f} times" if r > 1 else "down 97%", ha="right", va="center")
        a.plot([0.05, WIDTH - 0.05], [y - 0.185] * 2, color=LIGHT, lw=0.6)
    a.text(0.05, 0.02, "Income in 2011 dollars. “Now” is the latest year available, 2021 to 2026. Schooling: 1910.", fontsize=7.2, color=GREY)
    return f


def n07_emerge():
    rng = np.random.default_rng(7)
    g = (rng.random((20, 20)) < 0.55).astype(int)
    frames = [g.copy()]
    for step in range(1, 13):
        for i in rng.permutation(400):
            r, c = divmod(i, 20)
            near = [g[(r + dr) % 20, (c + dc) % 20] for dr in (-1, 0, 1) for dc in (-1, 0, 1) if dr or dc]
            if sum(near) != 4:
                g[r, c] = int(sum(near) > 4)
        if step in (1, 12):
            frames.append(g.copy())
    f, a = canvas(2.05)
    w = 1.65
    for k, (fr, s) in enumerate(zip(frames, ["Start", "After 1 round", "After 12 rounds"])):
        x = 0.05 + k * 1.9
        a.imshow(1 - fr, cmap="gray", vmin=0, vmax=1.15, extent=(x, x + w, 0.32, 0.32 + w), interpolation="nearest", aspect="auto")
        a.add_patch(Rectangle((x, 0.32), w, w, fc="none", ec=INK, lw=0.8))
        a.text(x, 0.12, s, fontweight="bold", va="center")
        a.text(x + w, 0.12, f"black {fr.mean():.0%}", ha="right", va="center", color=GREY)
    a.set(xlim=(0, WIDTH), ylim=(0, 2.05))
    return f


def n08_loop():
    f, a = canvas(2.5)
    c, rx, ry = (WIDTH / 2, 1.25), 1.75, 0.9
    s = ["Steady money", "Longer promises", "Homes, schools,\nfactories", "More members,\nmore value"]
    t = [90, 0, -90, 180]
    p = [(c[0] + rx * np.cos(np.radians(q)), c[1] + ry * np.sin(np.radians(q))) for q in t]
    for (x, y), n in zip(p, s):
        box(a, x - 0.68, y - 0.22, 1.36, 0.44, n, fc="white")
    for (p1, p2) in [((p[0][0] + 0.72, p[0][1]), (p[1][0], p[1][1] + 0.27)), ((p[1][0], p[1][1] - 0.27), (p[2][0] + 0.72, p[2][1])),
                     ((p[2][0] - 0.72, p[2][1]), (p[3][0], p[3][1] - 0.27)), ((p[3][0], p[3][1] + 0.27), (p[0][0] - 0.72, p[0][1]))]:
        arrow(a, p1, p2, INK, 1.4, curve=-0.25, scale=12)
    bold(a, *c, "Network\ncapital", ha="center", va="center", fontsize=11)
    return f


def n09_fuel():
    d = read("fuel_swings.csv")
    f, a = chart(3.0, left=0.08, bottom=0.16)
    x, y = np.array([[float(r["fuel"]), float(r["std"])] for r in d]).T
    a.plot(x, y, "o", ms=4.5, color=MID, mec="white", mew=0.6)
    for iso, n, dx, dy, ha in [("NOR", "Norway", 0, -10, "center"), ("VEN", "Venezuela", -6, 0, "right"), ("USA", "United States", 7, -3, "left"),
                               ("SGP", "Singapore", 7, 3, "left"), ("SAU", "Saudi Arabia", 0, -10, "center"),
                               ("AZE", "Azerbaijan", -6, 0, "right")]:
        r = next((r for r in d if r["iso3"] == iso), None)
        if r:
            p = float(r["fuel"]), float(r["std"])
            dot(a, *p, INK, 6)
            a.annotate(n, p, xytext=(dx, dy), textcoords="offset points", ha=ha, va="center",
                       bbox=dict(fc="white", ec="none", pad=0.4, alpha=0.85))
    a.set(xlim=(-2, 102), ylim=(0, 16))
    out = int((y > 16).sum())
    a.set_yticks([0, 5, 10, 15], ["0", "5", "10", "15 pts"]); a.set_xticks([0, 25, 50, 75, 100], ["0", "25", "50", "75", "100%"])
    a.set_xlabel("Fuel as a share of goods exports")
    if out:
        a.text(0.99, 0.98, f"{out} countries above 16 not shown", transform=a.transAxes, ha="right", va="top", color=GREY, fontsize=7.8)
    return f


def n10_inter():
    f, a = canvas(2.4)
    for x, s, n in [(2.1, "Objective", "loaves delivered,\nhours worked"), (3.45, "Subjective", "my hopes,\nmy fears")]:
        a.add_patch(Circle((x, 1.05), 1.0, fc=INK, alpha=0.08, lw=0))
        a.add_patch(Circle((x, 1.05), 1.0, fc="none", ec=INK, lw=1.1))
        left = x < 2.7
        tx = x - 0.36 if left else x + 0.36
        bold(a, tx, 1.3, s, ha="center"); a.text(tx, 0.9, n, ha="center", va="center", color=GREY)
    bold(a, WIDTH / 2, 1.05, "Money", ha="center", va="center", fontsize=9)
    a.plot([WIDTH / 2] * 2, [1.18, 2.14], color=INK, lw=0.7)
    a.text(WIDTH / 2, 2.2, "Intersubjective: what we expect of each other", ha="center", fontweight="bold")
    return f


def n11_versions():
    d = [("1792", "Launched, fixed to silver and gold"), ("1862", "Paper greenbacks, not redeemable for a time"),
         ("1879", "Paper can be swapped for gold again"), ("1913", "Federal Reserve becomes the issuer"),
         ("1933", "Gold option removed for citizens"), ("1944", "Other currencies fixed to the dollar"),
         ("1971", "Gold option removed for governments"), ("2012", "2% inflation target announced")]
    f, a = canvas(2.75)
    a.plot([0.85] * 2, [0.15, 2.6], color=INK, lw=1.2)
    for i, (y0, s) in enumerate(d):
        y = 2.52 - i * 0.325
        bold(a, 0.68, y, y0, ha="right", va="center")
        gone = "removed" in s or "not redeemable" in s
        dot(a, 0.85, y, "white" if gone else INK, 8, mec=INK, mew=1.2)
        a.text(1.05, y, s, va="center")
    dot(a, 4.25, 0.45, INK, 7); a.text(4.38, 0.45, "feature added", va="center", color=GREY)
    dot(a, 4.25, 0.24, "white", 7, mec=INK, mew=1.2); a.text(4.38, 0.24, "feature removed", va="center", color=GREY)
    return f


def n12_convexity():
    f, a = chart(2.4, left=0.08, bottom=0.2)
    v = [100 * ((1.05 / (1 + i / 100)) ** 10 - 1) for i in range(7)]
    for i, y in enumerate(v):
        a.bar(i, y, width=0.62, color=INK if i == 2 else SOFT, lw=0)
        bold(a, i, y + (1.5 if y >= -0.01 else -1.5), f"{y:+.0f}%".replace("-", "−") if abs(y) > 0.5 else "0", ha="center", va="bottom" if y >= -0.01 else "top")
    a.axhline(0, color=INK, lw=0.8); a.spines["bottom"].set_visible(False)
    a.set(ylim=(-17, 75), xlim=(-0.5, 6.5)); a.set_yticks([0, 25, 50], ["0", "25", "50%"])
    a.set_xticks(range(7), [f"{i}%" for i in range(7)]); a.set_xlabel("Inflation over the ten years")
    a.text(2.36, 38.6, "what the lender expected", va="center", color=GREY)
    return f


def n13_equity():
    f, a = canvas(2.2)
    s = 1.65 / 300
    for x, t, house, loan in [(0.9, "The day they buy", 300, 270), (3.3, "After the fall", 222, 270)]:
        bold(a, x, 2.05, t)
        a.add_patch(Rectangle((x, 0.25), 0.8, house * s, fc=SOFT, lw=0))
        a.add_patch(Rectangle((x + 0.9, 0.25), 0.8, loan * s, fc=INK, lw=0))
        a.text(x + 0.4, 0.25 + house * s / 2, f"House\n\\${house},000", ha="center", va="center")
        a.text(x + 1.3, 0.25 + loan * s / 2, f"Loan\n\\${loan},000", ha="center", va="center", color="white")
        a.plot([x - 0.05, x + 1.75], [0.25] * 2, color=INK, lw=0.8)
        a.text(x + 0.85, 0.08, "owner has \\$30,000" if house > loan else "owner is \\$48,000 under", ha="center", va="center", color=GREY)
    return f


def n14_solutions():
    f, a = canvas(2.95)
    x0, y0, w, h = 0.95, 0.5, 4.45, 2.2
    a.plot([x0, x0 + w], [y0] * 2, color=INK, lw=0.8); a.plot([x0] * 2, [y0, y0 + h], color=INK, lw=0.8)
    steps = [("Restructuring", "lender and borrower\nsettle it", "white", INK), ("Austerity", "borrowers and\nworkers pay", LIGHT, INK),
             ("Redistribution", "taxpayers\nrescue lenders", MID, INK), ("Debasement", "everyone holding\nmoney pays", INK, "white")]
    bw = w / 4
    for i, (n, d, c, tc) in enumerate(steps):
        hh = 0.78 + i * 0.44
        a.add_patch(Rectangle((x0 + i * bw + 0.03, y0), bw - 0.06, hh, fc=c, ec=INK, lw=0.8))
        a.text(x0 + (i + 0.5) * bw, y0 + hh - 0.17, n, ha="center", va="center", fontweight="bold", color=tc, fontsize=8)
        a.text(x0 + (i + 0.5) * bw, y0 + hh - 0.5, d, ha="center", va="center", color=tc, fontsize=7.4)
    a.text(x0, 0.32, "small problem", va="center", color=GREY); a.text(x0 + w, 0.32, "larger than any group can carry", ha="right", va="center", color=GREY)
    bold(a, x0 + w / 2 - 0.35, 0.32, "Size", ha="center", va="center")
    a.text(x0 + 0.03, 0.1, "first answer", va="center", color=GREY); a.text(x0 + w, 0.1, "terminal answer", ha="right", va="center", color=GREY)
    a.text(0.05, y0 + h - 0.05, "Power of\nthe groups\nit reaches", va="top", fontweight="bold")
    return f


def n15_who():
    cols = ["Lenders", "Borrowers", "Workers", "Taxpayers", "Holders\nof cash"]
    rows = [("Restructuring", 5, 2, 1, 1, 1), ("Austerity", 1, 4, 5, 3, 1), ("Redistribution", 1, 1, 2, 5, 1), ("Debasement", 4, 1, 3, 2, 5)]
    shade = {1: "#ffffff", 2: "#e4e4e4", 3: "#b5b5b5", 4: "#6e6e6e", 5: "#161616"}
    word = {1: "little", 2: "some", 3: "part", 4: "much", 5: "most"}
    f, a = canvas(1.85)
    x0, w, h = 1.15, 0.86, 0.33
    for j, c in enumerate(cols):
        a.text(x0 + (j + 0.5) * w, 1.52, c, ha="center", va="bottom", fontweight="bold", fontsize=8)
    for i, r in enumerate(rows):
        y = 1.12 - i * (h + 0.03)
        bold(a, 0.05, y + h / 2, r[0], va="center")
        for j, v in enumerate(r[1:]):
            a.add_patch(Rectangle((x0 + j * w, y), w - 0.03, h, fc=shade[v], ec=GREY, lw=0.5))
            a.text(x0 + (j + 0.5) * w - 0.015, y + h / 2, word[v], ha="center", va="center", color="white" if v > 3 else INK, fontsize=7.8)
    return f


def n16_causes():
    f, a = canvas(2.15)
    y = 1.0
    for x, s, c, t in [(0.05, "Inputs", "white", INK), (2.15, "Process", LIGHT, INK), (4.25, "Things\npeople want", "white", INK)]:
        box(a, x, y - 0.28, 1.25, 0.56, s, fc=c, tc=t)
    arrow(a, (1.34, y), (2.11, y), INK, 1.6, scale=12); arrow(a, (3.44, y), (4.21, y), INK, 1.6, scale=12)
    arrow(a, (4.87, 1.32), (0.68, 1.32), GREY, 1.1, curve=0.22)
    a.text(WIDTH / 2, 1.88, "money", ha="center", va="center", color=GREY, bbox=dict(fc="white", ec="none", pad=2))
    for x, n, s in [(0.05, "2", "Too few inputs\noil, wheat, gas"), (2.15, "3", "A broken process\nclosed plants, jammed ports"), (4.25, "1", "Too much money\nprinting, easy credit")]:
        a.add_patch(Circle((x + 0.09, 0.5), 0.09, color=INK, lw=0)); a.text(x + 0.09, 0.495, n, color="white", ha="center", va="center", fontsize=7.5, fontweight="bold")
        h, r = s.split("\n"); bold(a, x + 0.24, 0.5, h, va="center", fontsize=8); a.text(x, 0.24, r, va="center", color=GREY, fontsize=7.6)
    return f


def panels(n, height, **k):
    f, ax = plt.subplots(1, n, figsize=(WIDTH, height))
    f.subplots_adjust(**{**dict(left=0.07, right=0.98, bottom=0.16, top=0.84, wspace=0.25), **k})
    for a in ax:
        a.grid(axis="y")
    return f, ax


def title(a, s, dy=1.06):
    a.text(0, dy, s, transform=a.transAxes, fontweight="bold", va="bottom")


def n17_process():
    d = read("meat_2020.csv"); m = range(12)
    f, ax = panels(2, 2.5, right=0.97)
    for a, t, inp, out, li, lo in [(ax[0], "Chicken", "live_chickens", "processed_poultry", "live chickens", "processed poultry"),
                                   (ax[1], "Red meat", "live_cattle", "processed_meat", "live cattle", "processed meat")]:
        a.plot(m, [float(r[out]) for r in d], color=INK, lw=2); a.plot(m, [float(r[inp]) for r in d], color=INK, lw=1.4, ls=DASH)
        a.set(ylim=(35, 160), xlim=(0, 11)); a.set_yticks([50, 100, 150]); a.set_xticks([0, 3, 6, 9], ["Jan", "Apr", "Jul", "Oct"]); title(a, t)
        a.text(10.9, 109, lo, ha="right"); a.text(10.9, 47 if inp == "live_chickens" else 72, li, ha="right", color=GREY)
    return f


def n18_episodes():
    d = read("episode_paths.csv"); f, a = chart(2.6, left=0.08, right=0.76, bottom=0.18)
    for g, ls, n in [("money only", "-", "Money-led"), ("input only", DASH, "Input-led")]:
        p = [(int(r["k"]), float(r["inflation"])) for r in d if r["group"] == g]
        a.plot(*zip(*p), color=INK, lw=2, ls=ls, marker="o", ms=4.5, mfc=INK if ls == "-" else "white", mec=INK)
        a.text(4.2, p[-1][1], n, va="center", fontweight="bold")
    a.set(xlim=(-2.1, 4.1), ylim=(0, 20)); a.set_yticks([0, 5, 10, 15, 20], ["0", "5", "10", "15", "20%"])
    a.set_xticks(range(-2, 5), ["−2", "−1", "start", "+1", "+2", "+3", "+4"]); a.set_xlabel("Years from the start of the episode")
    return f


def n19_growthafter():
    d = {r["group"]: r for r in read("growth_after_episode.csv")}; f, a = canvas(1.95)
    x = lambda v: 3.55 + v * 0.95
    for v in (-2, -1, 0, 1):
        a.plot([x(v)] * 2, [0.42, 1.88], color=INK if v == 0 else LIGHT, lw=0.8); a.text(x(v), 0.28, f"{v:+d}".replace("-", "−") if v else "0", ha="center", va="center")
    for i, (k, n) in enumerate([("money only", "Money-led"), ("input only", "Input-led"), ("both", "Both"), ("neither", "Neither")]):
        r = d[k]; y = 1.7 - i * 0.35; lo, hi, m = float(r["low"]), float(r["high"]), float(r["change"])
        bold(a, 0.05, y, n, va="center"); a.text(0.85, y, f"{r['n']} episodes", va="center", color=GREY, fontsize=7.8)
        a.plot([x(lo), x(hi)], [y, y], color=GREY, lw=1.6); dot(a, x(m), y, INK if hi < 0 else "white", 7, mec=INK)
    a.text(x(-0.5), 0.08, "Change in growth, percentage points", ha="center", va="center", color=GREY)
    return f


def n20_us2020s():
    d = read("us_drivers.csv"); x = [int(r["date"][:4]) + (int(r["date"][5:7]) - 1) / 12 for r in d]
    f, ax = panels(3, 2.35, wspace=0.32, left=0.075)
    for a, k, t in zip(ax, ["m2", "energy", "core"], ["Money (M2)", "Energy prices", "Core prices"]):
        y = [float(r[k]) for r in d]
        a.fill_between(x, 0, y, color=LIGHT, lw=0); a.plot(x, y, color=INK, lw=1.6); a.axhline(0, color=INK, lw=0.8); a.spines["bottom"].set_visible(False)
        i = int(np.argmax(y)); dot(a, x[i], y[i], size=5)
        when = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()[int(d[i]["date"][5:7]) - 1]
        a.text(x[i], y[i] + 2.5, f"{y[i]:.0f}%, {when} {d[i]['date'][:4]}" if k != "core" else f"{y[i]:.1f}%, {when} {d[i]['date'][:4]}", ha="center", fontsize=7.8, fontweight="bold")
        a.set(xlim=(2019, 2025), ylim=(-23, 50)); a.set_yticks([-20, 0, 20, 40], ["−20", "0", "20", "40%"]); a.set_xticks([2019, 2021, 2023], ["2019", "2021", "2023"]); title(a, t)
    return f


def n21_four():
    f, ax = plt.subplots(2, 2, figsize=(WIDTH, 4.7)); f.subplots_adjust(left=0.08, right=0.98, bottom=0.1, top=0.93, wspace=0.28, hspace=0.55)
    a = ax[0, 0]; v = [20.7, 9.8, 8.7, 7.7, 10.5, 10.2, 12.0, 19.6, 40.8]; edges = ["0", "1", "2", "3", "5", "8", "15", "40"]
    a.bar(range(9), v, width=0.7, color=[INK] + [SOFT] * 7 + [INK], lw=0); a.grid(axis="y"); a.set_xticks([i + 0.5 for i in range(8)], edges); a.set_yticks([0, 20, 40], ["0", "20", "40%"]); title(a, "(a) Years when output shrank"); a.set_xlabel("Inflation that year, %", fontsize=7.8)
    a = ax[0, 1]; d = read("deflation_years.csv"); up = sum(float(r["g"]) > 0 for r in d); n = len(d); a.axis("off"); title(a, f"(b) {n} years of falling prices"); s = up / n
    a.set(xlim=(0, 1), ylim=(0, 1)); a.add_patch(Rectangle((0, 0.4), s - 0.01, 0.3, fc=SOFT, lw=0)); a.add_patch(Rectangle((s, 0.4), 1 - s, 0.3, fc=INK, lw=0))
    a.text(s / 2, 0.55, f"output grew\n{s:.0%}", ha="center", va="center", fontweight="bold"); a.text((1 + s) / 2, 0.55, f"shrank\n{1 - s:.0%}", ha="center", va="center", color="white", fontweight="bold")
    a = ax[1, 0]; r2 = [("Indonesia", .17), ("China", .13), ("Italy", .12), ("New Zealand", .06), ("Japan", .05), ("Singapore", .04), ("UK", .03), ("US", .01), ("India", .00)]
    for i, (c, q) in enumerate(r2):
        a.barh(-i, 1, height=0.62, color=PALE, lw=0); a.barh(-i, q, height=0.62, color=INK, lw=0); a.text(-0.03, -i, c, ha="right", va="center", fontsize=7.6)
        a.text(q + 0.03, -i, f"{q:.0%}", va="center", fontsize=7.4)
    a.axis("off"); a.set(xlim=(-0.38, 1), ylim=(-8.6, 0.6)); title(a, "(c) Share of growth explained")
    a = ax[1, 1]; x, y = np.array([[float(r["cpi"]), float(r["g"])] for r in d]).T; a.plot(x, y, "o", ms=3, color=MID, mec="white", mew=0.3); a.grid(axis="y"); a.axhline(0, color=INK, lw=0.8); a.spines["bottom"].set_visible(False)
    a.set(xlim=(-12, 0.3), ylim=(-16, 21)); a.set_yticks([-10, 0, 10, 20], ["−10", "0", "10", "20%"]); a.set_xticks([-10, -5, 0], ["−10", "−5", "0%"]); a.set_xlabel("Inflation in the year", fontsize=7.8); title(a, "(d) Growth when prices fell")
    return f


def n22_inversions():
    d = read("yield_curve.csv"); x = np.array([int(r["date"][:4]) + (int(r["date"][5:7]) - 1) / 12 for r in d]); y = np.array([float(r["spread"]) for r in d]); rec = np.array([float(r["recession"]) for r in d])
    f, a = chart(2.7); a.fill_between(x, -3.2, 5, where=rec > 0, color=LIGHT, lw=0, step="mid"); a.plot(x, y, color=INK, lw=1.1); a.fill_between(x, y, 0, where=y < 0, color=INK, lw=0)
    a.axhline(0, color=INK, lw=0.8); a.spines["bottom"].set_visible(False); a.set(xlim=(1962, 2027), ylim=(-3.2, 5)); a.set_yticks([-2, 0, 2, 4], ["−2", "0", "2", "4 pts"]); a.set_xticks(range(1970, 2021, 10))
    a.text(1986.5, -1.4, "black: short rates\nabove long rates", va="center"); a.text(1993, 4.45, "gray bands: recessions", color=GREY, va="center", bbox=dict(fc="white", ec="none", pad=1))
    return f


def n23_term():
    f, a = canvas(1.85)
    for i, (n, v) in enumerate([("Next year", 2.8), ("Next 2 years", 1.9), ("Next 5 years", 1.3), ("Next 10 years", 1.1), ("5 years, starting in 5", 0.4)]):
        y = 1.68 - i * 0.31; a.text(1.6, y, n, ha="right", va="center"); hbar(a, 1.7, y, v * 1.1, 0.2, INK if i in (0, 4) else MID); bold(a, 1.78 + v * 1.1, y, f"+{v:.1f}", va="center")
    a.text(1.7, 0.1, "Rise in expected inflation, percentage points", color=GREY)
    return f


def n24_leadlag():
    d = read("lead_lag.csv"); f, ax = panels(2, 2.5, bottom=0.24, wspace=0.2)
    for a, g, t in zip(ax, ["rich", "emerging"], ["32 rich economies", "46 emerging economies"]):
        for r in (r for r in d if r["group"] == g):
            k = int(r["lag"]); a.plot([k, k], [float(r["low"]), float(r["high"])], color=GREY, lw=1.5); dot(a, k, float(r["r"]), INK, 5.5)
        a.axhline(0, color=INK, lw=0.8); a.spines["bottom"].set_visible(False); a.set(ylim=(-0.62, 0.62), xlim=(-4.6, 4.6)); a.set_yticks([-0.5, 0, 0.5], ["−0.5", "0", "0.5"]); a.set_xticks([-4, -2, 0, 2, 4], ["−4", "−2", "same\nyear", "+2", "+4"]); title(a, t)
    f.text(0.29, 0.03, "growth earlier  ←  years  →  growth later", ha="center", color=GREY, fontsize=7.6); f.text(0.77, 0.03, "growth earlier  ←  years  →  growth later", ha="center", color=GREY, fontsize=7.6)
    return f


def n25_exports():
    f, a = canvas(1.75)
    for x0, t, v, s, u in [(1.15, "Swing in growth", (3.2, 3.7, 4.5), 0.33, " pts"), (3.6, "Response to the world", (0.53, 1.28, 1.25), 1.05, "")]:
        bold(a, x0, 1.58, t)
        for i, q in enumerate(v):
            y = 1.28 - i * 0.38; hbar(a, x0, y, q * s, 0.24, INK if i == 2 else MID); bold(a, x0 + q * s + 0.07, y, f"{q:.1f}{u}" if u else f"{q:.2f}", va="center")
    for i, n in enumerate(["Export least", "Middle", "Export most"]):
        a.text(1.05, 1.28 - i * 0.38, n, ha="right", va="center", fontweight="bold" if i == 2 else "normal")
    a.text(3.6, 0.17, "1 = moves one for one", color=GREY)
    return f


def n26_booms():
    d = read("booms.csv"); f, a = chart(3.1, bottom=0.15)
    short = {"Korea, Rep.": "South Korea", "Hong Kong SAR, China": "Hong Kong"}
    at = {"JPN": (7, 1, "left"), "ISR": (0, 9, "center"), "KOR": (-7, 0, "right"), "GRC": (-7, -2, "right"), "PRT": (0, 9, "center"), "ESP": (0, -9, "center"), "KHM": (7, 0, "left"), "THA": (-4, -9, "center")}
    for r in d:
        p = float(r["g10"]), float(r["p10"]); dot(a, *p, INK, 6.5); dx, dy, ha = at.get(r["iso3"], (7, 0, "left"))
        a.annotate(f"{short.get(r['name'], r['name'])}, {r['year']}", p, xytext=(dx, dy), textcoords="offset points", ha=ha, va="center", fontsize=8)
    a.axhline(2, color=SOFT, lw=6, zorder=1); a.text(6.55, 1.1, "2%", color=GREY, va="center")
    a.set(xlim=(6.4, 12.6), ylim=(0, 15)); a.set_yticks([0, 5, 10, 15], ["0", "5", "10", "15%"]); a.set_xticks(range(7, 13), [f"{i}" for i in range(7, 12)] + ["12%"]); a.set_xlabel("Average growth per year over the best ten years")
    a.text(0.0, 0.985, "Typical inflation", transform=a.transAxes, color=GREY, va="top", bbox=dict(fc="white", ec="none", pad=1.5))
    return f


def n27_beta():
    d = [("Mexico", .26), ("Australia", .23), ("Singapore", .21), ("Saudi Arabia", .19), ("United Kingdom", .18), ("Brazil", .17), ("Chile", .15), ("Nigeria", .15), ("Germany", .13), ("India", .13), ("Türkiye", .12), ("United States", .11), ("Japan", .07), ("Thailand", .03), ("China", 0), ("South Korea", 0)]
    f, a = canvas(3.45)
    for i, (n, v) in enumerate(d):
        y = 3.12 - i * 0.187; a.text(1.2, y, n, ha="right", va="center", fontsize=8); hbar(a, 1.3, y, 3.7, 0.135, PALE); hbar(a, 1.3, y, 3.7 * v, 0.135, INK); a.text(5.08, y, f"{v:.0%}", va="center", fontsize=8)
    bold(a, 1.3, 3.3, "Shared with the world"); a.text(5.0, 3.3, "the country’s own", ha="right", color=GREY)
    return f


def n28_cost():
    f, a = canvas(2.3); big = 2.1; a.add_patch(Rectangle((0.05, 0.1), big, big, fc=LIGHT, lw=0)); s2 = big * 0.0052 ** 0.5; s1 = big * 0.0007 ** 0.5
    a.add_patch(Rectangle((0.05, 0.1), s2, s2, fc=GREY, lw=0)); a.add_patch(Rectangle((0.05, 0.1), s1, s1, fc=INK, lw=0))
    bold(a, 2.45, 1.95, "\\$33 trillion", fontsize=12); a.text(2.45, 1.76, "a year of American output", color=GREY)
    bold(a, 2.45, 1.12, "\\$172 billion, or 0.52%", fontsize=10); a.text(2.45, 0.94, "2% of notes at home and checking balances", color=GREY)
    bold(a, 2.45, 0.42, "\\$24 billion, or 0.07%", fontsize=10); a.text(2.45, 0.24, "2% of notes at home", color=GREY)
    a.plot([0.05 + s2, 2.4], [0.1 + s2 * 0.8, 1.05], color=INK, lw=0.7); a.plot([0.05 + s1, 2.4], [0.1 + s1 / 2, 0.35], color=INK, lw=0.7)
    return f


def n29_neighbors():
    f, a = canvas(1.45); x0, s = 1.65, 3.0 / 105
    for i, (n, v, c) in enumerate([("Both, at the start", 60, MID), ("The box, ten years on", 49.2, SOFT), ("The house, ten years on", 103.1, INK)]):
        y = 1.22 - i * 0.4; a.text(x0 - 0.1, y, n, ha="right", va="center", fontweight="bold" if i else "normal"); hbar(a, x0, y, v * s, 0.26, c); bold(a, x0 + v * s + 0.08, y, f"\\${v:.0f},000", va="center")
    a.text(x0, 0.07, "In money of the starting year. House value less the loan.", color=GREY, fontsize=7.8)
    return f


def n30_cantillon():
    rng = np.random.default_rng(4); pts = [np.array([0.75, 1.25])]
    while len(pts) < 46:
        q = np.array([rng.uniform(0.3, 5.25), rng.uniform(0.45, 2.2)])
        if min(np.hypot(*(q - p)) for p in pts) > 0.3: pts.append(q)
    p = np.array(pts); n = len(p); dist = np.hypot(*(p[:, None] - p[None]).transpose(2, 0, 1)); E = set()
    for i in range(n):
        for j in np.argsort(dist[i])[1:4]: E.add((min(i, j), max(i, j)))
    order = np.argsort(p[:, 0])
    for u, v in zip(order, order[1:]):
        if dist[u, v] < 0.55: E.add((min(u, v), max(u, v)))
    hop = {0: 0}; q = [0]
    while q:
        u = q.pop(0)
        for i, j in E:
            for x, y in ((i, j), (j, i)):
                if x == u and y not in hop: hop[y] = hop[u] + 1; q.append(y)
    f, a = canvas(2.5)
    for i, j in E: a.plot(*zip(p[i], p[j]), color=GREY, lw=0.6, zorder=1)
    m = max(hop.values())
    for i in range(n):
        g = 0.07 + 0.93 * min(hop.get(i, m) / (m * 0.85), 1); a.plot(*p[i], "o", ms=17 if i == 0 else 9.5, color=str(g), mec=INK, mew=0.9, zorder=2)
    a.text(p[0][0], p[0][1], "new\nmoney", color="white", ha="center", va="center", fontsize=5, fontweight="bold", zorder=3)
    a.text(0.05, 0.12, "first to receive: old prices", color=INK, va="center", fontweight="bold"); a.text(WIDTH - 0.05, 0.12, "last to receive: new prices", ha="right", va="center", color=GREY)
    return f


def n31_stable():
    f, a = canvas(1.45)
    for i, (n, v, s, c) in enumerate([("Everything on the ledgers", 62, "\\$62 trillion", SOFT), ("Without robots and shuffling", 4.2, "\\$4.2 trillion", GREY), ("Payments for goods and services", 0.45, "about \\$0.35 to \\$0.55 trillion", INK)]):
        y = 1.2 - i * 0.42; a.text(2.02, y, n, ha="right", va="center", fontweight="bold" if i == 2 else "normal"); hbar(a, 2.12, y, v / 62 * 2.5, 0.26, c); bold(a, 2.2 + v / 62 * 2.5, y, s, va="center")
    return f


def n32_stakes():
    f, ax = panels(2, 2.6, right=0.97, bottom=0.18, wspace=0.42); a = ax[0]; t = np.linspace(0, 30, 100)
    for g, ls in [(2, "-"), (4, DASH), (6, ":")]:
        y = 100 * (1 + g / 100) ** t; a.plot(t, y, color=INK, lw=1.8, ls=ls); a.text(30.6, y[-1], f"{g}%: {y[-1]:.0f}", va="center", fontweight="bold", fontsize=8)
    a.set(xlim=(0, 30), ylim=(0, 620)); a.set_yticks([0, 200, 400, 600]); a.set_xticks([0, 10, 20, 30]); a.set_xlabel("Years"); title(a, "Income per person"); a = ax[1]
    for i, (n, v) in enumerate([("shrank", 23), ("0–2%", 27), ("2–4%", 34), ("over 4%", 39)]):
        a.bar(i, v, width=0.66, color=INK if i == 3 else SOFT, lw=0); bold(a, i, v + 1.2, f"{v}%", ha="center")
    a.set(ylim=(0, 48)); a.set_yticks([]); a.grid(False); a.set_xticks(range(4), ["shrank", "0–2%", "2–4%", "over 4%"], fontsize=7.8); a.set_xlabel("Yearly growth in income"); title(a, "Fall in child deaths, per decade")
    return f


def n33_productivity():
    f, a = canvas(1.95)
    for i, (n, v, s) in enumerate([("1950–73", 2.7, "postwar boom"), ("1973–95", 1.4, "computers arrive"), ("1995–2005", 3.0, "businesses rebuild around them"), ("2005–19", 1.4, "smartphones, free services"), ("2019–26", 2.3, "remote work, first AI tools")]):
        y = 1.78 - i * 0.35; a.text(0.95, y, n, ha="right", va="center", fontweight="bold"); hbar(a, 1.05, y, v * 0.68, 0.23, INK if i == 2 else MID); bold(a, 1.12 + v * 0.68, y, f"{v:.1f}%", va="center"); a.text(3.62, y, s, va="center", color=GREY)
    a.text(1.05, 0.07, "a year", color=GREY)
    return f


def n34_china():
    d = read("china_credit.csv"); x = [int(r["year"]) for r in d]; f, ax = panels(2, 2.3, left=0.08)
    a = ax[0]; y = [float(r["credit"]) for r in d]; a.plot(x, y, color=INK, lw=2); a.set(xlim=(2000, 2024.5), ylim=(0, 220)); a.set_yticks([0, 50, 100, 150, 200], ["0", "50", "100", "150", "200%"]); title(a, "Private debt, share of GDP")
    a = ax[1]; y = [float(r["growth"]) for r in d]; a.bar(x, y, width=0.7, color=MID, lw=0); a.set(xlim=(1999.4, 2024.6), ylim=(0, 15.5)); a.set_yticks([0, 5, 10, 15], ["0", "5", "10", "15%"]); title(a, "Growth in output")
    for a in ax: a.set_xticks([2000, 2010, 2020])
    return f


def n35_chocolate():
    f, a = canvas(1.05)
    for i, (n, v, c) in enumerate([("1913", 14.2, INK), ("2026", 2.8, INK)]):
        y = 0.8 - i * 0.42; bold(a, 0.05, y, n, va="center", fontsize=11)
        for k in range(int(np.ceil(v))):
            w = min(1, v - k); hbar(a, 0.65 + k * 0.265, y, 0.235 * w, 0.27, c)
        bold(a, 0.72 + v * 0.265, y, f"{v:.0f} minutes", va="center")
    return f


def n36_credit_per_person():
    d = read("credit_per_person.csv")
    f, ax = panels(2, 2.9, left=0.1, bottom=0.17)
    show = {"United States": ("US", 6, -9, "left"), "Euro area": ("Euro area", -9, 5, "right"), "Japan": ("Japan", 6, -8, "left"),
            "China": ("China", -6, 4, "right"), "Brazil": ("Brazil", -7, 1, "right"), "India": ("India", 0, 7, "center"),
            "Argentina": ("Argentina", 6, -8, "left"), "Mexico": ("Mexico", 7, -5, "left"), "Switzerland": ("Switzerland", -4, 7, "right")}
    for a, key, t in [(ax[0], "credit_pp", "Private debt per person"), (ax[1], "service_pp", "Debt payments per person, a year")]:
        r = [q for q in d if q[key]]
        x = np.array([float(q["gdp_pp"]) for q in r]); y = np.array([float(q[key]) for q in r])
        s, k = np.polyfit(np.log(x), np.log(y), 1); g = np.array([2300, 120000.0])
        a.plot(g, np.exp(k) * g ** s, color=GREY, lw=1)
        a.plot(x, y, "o", ms=4.5, color=MID, mec="white", mew=0.6)
        for q, px, py in zip(r, x, y):
            if q["country"] in show:
                n, dx, dy, ha = show[q["country"]]
                if n == "China" and key == "service_pp":
                    dx, dy, ha = 6, -9, "left"
                if n == "Switzerland" and key == "service_pp":
                    dy = 13
                dot(a, px, py, INK, 5.5)
                a.annotate(n, (px, py), xytext=(dx, dy), textcoords="offset points", ha=ha, fontsize=7.8, zorder=5,
                           bbox=dict(fc="white", ec="none", pad=0.4))
        a.set_xscale("log"); a.set_yscale("log"); a.set_xlim(1800, 170000)
        a.set_xticks([3000, 10000, 30000, 100000], ["\\$3,000", "\\$10,000", "\\$30,000", "\\$100,000"], fontsize=7.6); a.set_xlabel("GDP per person")
        title(a, t)
    ax[0].set_ylim(1200, 500000); ax[0].set_yticks([3000, 10000, 30000, 100000, 300000], ["\\$3k", "\\$10k", "\\$30k", "\\$100k", "\\$300k"])
    ax[1].set_ylim(150, 50000); ax[1].set_yticks([300, 1000, 3000, 10000, 30000], ["\\$300", "\\$1k", "\\$3k", "\\$10k", "\\$30k"])
    for a in ax: a.minorticks_off()
    return f


def n37_network_size():
    d = read("network_size.csv")
    n, y, v = np.log(np.array([[float(r["people"]), float(r["gdp_pp"]), float(r["money_usd"])] for r in d])).T
    X = np.column_stack([np.ones(len(n)), n, y]); b = np.linalg.lstsq(X, v, rcond=None)[0]
    z = v - n - b[2] * y; z = np.exp(z - np.median(z)); n = np.exp(n)
    f, a = chart(3.1, left=0.09, right=0.97, bottom=0.15, top=0.93)
    g = np.array([5e4, 2e9]); mid = np.exp(np.median(np.log(n)))
    a.plot(g, (g / mid), color=INK, lw=1.2, ls=DASH)
    a.plot(g, np.exp((b[1] - 1) * np.log(g / mid)), color=GREY, lw=1.4)
    a.plot(n, z, "o", ms=4.6, color=MID, mec="white", mew=0.6)
    show = {"China": ("China", -8, 5, "right"), "India": ("India", 0, -12, "center"), "United States": ("United States", 4, -13, "left"), "Japan": ("Japan", 0, 7, "center"),
            "Switzerland": ("Switzerland", 0, 7, "center"), "Iceland": ("Iceland", 0, -12, "center"), "Nigeria": ("Nigeria", 0, -12, "center"), "Aruba": ("Aruba", 6, -10, "center")}
    for r, px, py in zip(d, n, z):
        if r["country"] in show:
            s, dx, dy, ha = show[r["country"]]; dot(a, px, py, INK, 5.6)
            a.annotate(s, (px, py), xytext=(dx, dy), textcoords="offset points", ha=ha, fontsize=8, zorder=5, bbox=dict(fc="white", ec="none", pad=0.4))
    a.set_xscale("log"); a.set_yscale("log"); a.set(xlim=(5e4, 2.2e9), ylim=(0.1, 30))
    a.set_yticks([0.1, 0.3, 1, 3, 10, 30], ["0.1", "0.3", "1", "3", "10", "30"])
    a.set_xticks([1e5, 1e6, 1e7, 1e8, 1e9], ["100,000", "1 million", "10 million", "100 million", "1 billion"]); a.minorticks_off()
    a.set_xlabel("People in the network")
    a.text(mid * 9, 13, "Metcalfe's law", ha="right", va="center", fontweight="bold")
    a.text(0, 1.02, "Money per person, allowing for income (typical = 1)", transform=a.transAxes, color=GREY, va="bottom")
    return f


FIGURES = {n: fn for n, fn in list(globals().items())
           if callable(fn) and len(n) > 3 and n[0] in "fsn" and n[1].isdigit()}


def main(names):
    setup()
    for name in names or FIGURES:
        f = FIGURES[name]()
        f.savefig(HERE / f"{name}.pdf", metadata={"CreationDate": None})
        plt.close(f)
    print(f"Drew {len(names or FIGURES)} figures")


if __name__ == "__main__":
    main(sys.argv[1:])
