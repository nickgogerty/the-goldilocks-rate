#!/usr/bin/env python3
"""Draw every figure in The Goldilocks Rate as a vector PDF.

Usage: python3 make_figures.py [name ...]     (default: all figures)
Needs: matplotlib, numpy, and the TeX Gyre Heros fonts.
Data:  data/*.csv. Figures marked "schematic" in the book use no data.

Style: black, greys and one yellow. Blue means money that is too cold
(gaining value), red means too hot (losing it fast). Figures are drawn at
the width of the text block, so 8.5 pt here is 8.5 pt on the page.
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
YELLOW, BLUE, RED = "#ffcb05", "#0b4f9e", "#c01a1a"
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
        "axes.linewidth": 0.8, "grid.color": LIGHT, "grid.linewidth": 0.6,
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
    a.add_patch(Rectangle((x(0.5), y - 0.09), x(3) - x(0.5), 0.18, color=YELLOW, lw=0))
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
    a.add_patch(Rectangle((0.05, y), small, small, color=YELLOW, lw=0))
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
    a.contourf(xs, ys, inside, levels=[0, 9], colors=[YELLOW])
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
            dot(a, cx, 1.48, YELLOW, 22, mec=INK, mew=1)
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
                              color=YELLOW if start > 1900 else INK, lw=0))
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
    stops = [(0, BLUE), (0.27, BLUE), (0.40, YELLOW), (0.60, YELLOW), (0.73, RED), (1, RED)]
    cmap = matplotlib.colors.LinearSegmentedColormap.from_list("states", stops)
    a.imshow(np.linspace(0, 1, 600)[None], extent=(left, right, y, y + h), cmap=cmap, aspect="auto")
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
        a.bar(y, v, width=0.72, color=BLUE if v < 0 else "#9a9a9a", lw=0)
    a.axhline(0, color=INK, lw=0.8)
    a.spines["bottom"].set_visible(False)
    a.set_yticks([-2, 0, 2, 4, 6, 8], ["−2", "0", "2", "4", "6", "8%"])
    a.set(xlim=(1979.2, d[-1][0] + 0.8), ylim=(-2.1, 8.4))
    a.set_xticks(range(1980, 2021, 10))
    a.text(2005, 2.25, "Falling prices in most years", ha="center", color=BLUE, fontweight="bold")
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
            a.add_patch(Rectangle((x0 + j * w, y), w - 0.03, h, color=YELLOW if on[j] else PALE, lw=0))
            a.text(x0 + (j + 0.5) * w - 0.015, y + h / 2, words[j], ha="center", va="center", fontsize=8)
    return f


# ---------------------------------------------------------------- Part II

def f06_scorecard():
    cols = ["Divisible", "Uniform", "Durable", "Portable", "Verifiable", "Little value\nof its own"]
    rows = [("Cattle", 1, 1, 2, 2, 3, 1), ("Salt", 3, 3, 2, 2, 2, 2), ("Cowrie shells", 2, 3, 4, 3, 3, 4),
            ("Silver", 3, 4, 5, 3, 3, 2), ("Gold", 3, 4, 5, 4, 3, 2), ("Paper", 5, 5, 3, 5, 3, 5),
            ("Electronic", 5, 5, 5, 5, 4, 5), ("Blockchain", 5, 5, 5, 5, 5, 5)]
    shade = {1: "#ffffff", 2: "#fff3c4", 3: "#ffe582", 4: "#ffd83f", 5: "#ffcb05"}
    f, a = canvas(2.95)
    x0, w, h = 1.05, 0.74, 0.285
    for j, c in enumerate(cols):
        a.text(x0 + (j + 0.5) * w, 2.57, c, ha="center", va="bottom", fontsize=7.8, fontweight="bold")
    for i, r in enumerate(rows):
        y = 2.2 - i * (h + 0.02)
        a.text(0.05, y + h / 2, r[0], va="center", fontweight="bold")
        for j, v in enumerate(r[1:]):
            a.add_patch(Rectangle((x0 + j * w, y), w - 0.02, h, fc=shade[v], ec=LIGHT, lw=0.5))
            a.text(x0 + (j + 0.5) * w - 0.01, y + h / 2, str(v), ha="center", va="center")
    return f


def f07_melt():
    f, a = canvas(2.3)
    t = np.linspace(0, 1, 200)
    x = 0.1 + t * 3.75
    metal = 0.55 + 1.35 * t**1.7
    face = np.full_like(t, 1.25)
    a.fill_between(x, face, metal, where=metal >= face, color=YELLOW, lw=0)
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
        a.add_patch(Rectangle((1.05, y - 0.09), v / 100 * 4.0, 0.18, color=YELLOW if i == 0 else "#9a9a9a", lw=0))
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
    a.plot(x, y, "o", ms=5, color="#9a9a9a", mec="white", mew=0.7)
    for name, dx, dy, ha in [("Japan", -7, 5, "right"), ("Nigeria", 7, -4, "left"), ("Sweden", 0, -12, "center"),
                             ("China", -7, 3, "right"), ("India", -7, 3, "right"), ("Euroland", -7, 5, "right")]:
        r = next(r for r in d if r["country"] == name)
        p = float(r["ypc"]), float(r["vpc"])
        dot(a, *p, YELLOW, 6.5, mec=INK, mew=1)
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
        dot(a, x(h), y, RED, 8)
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
    a.axvline(1994.5, ymax=0.9, color=RED, lw=1)
    bold(a, 1995, 2300, "July 1994: the real", color=RED, va="center")
    peak = max(d, key=lambda r: r[1])
    dot(a, *peak, size=6)
    a.text(peak[0] - 0.6, peak[1] * 1.25, f"{peak[0]}: {peak[1]:,.0f}%", ha="right", va="center")
    return f


def f10_endings():
    f, a = canvas(1.15)
    d = [("New name or unit", 35, YELLOW), ("Inflation", 20, RED), ("Everything else", 45, LIGHT)]
    x, scale = 0.05, (WIDTH - 0.1) / 100
    for name, v, c in d:
        a.add_patch(Rectangle((x, 0.42), v * scale - 0.025, 0.34, color=c, lw=0))
        bold(a, x, 0.86, f"{v}%", fontsize=11)
        a.text(x, 0.22, name)
        x += v * scale
    a.text(WIDTH - 0.07, 0.05, "break-up, end of empire, union, dollarisation", ha="right", color=GREY, fontsize=7.8)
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
                a.add_patch(Rectangle((x, 0.08), w, h, color=YELLOW, lw=0))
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
    dot(a, x[i], y[i], YELLOW, 7, mec=INK)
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
    arrow(a, (3.85, 1.65), (3.85, 0.47), RED, 2, scale=14)
    for px, py, s in [(0.55, 0.45, "Hedge\nborrowers"), (1.45, 0.85, "Confidence\ngrows"),
                      (2.35, 1.25, "Speculative\nborrowers"), (3.25, 1.65, "Ponzi\nborrowers")]:
        a.text(px, py + 0.08, s, ha="center", va="bottom", fontweight="bold" if "borrowers" in s else "normal")
    bold(a, 4.02, 1.35, "Lenders stop", color=RED)
    a.text(4.02, 1.02, "forced sales,\nfalling prices,\nunpaid debts", color=GREY, va="center", linespacing=1.25)
    a.text(1.9, 0.12, "Up by the stairs: years", ha="center", color=GREY)
    a.text(4.5, 0.12, "Down by the lift: weeks", ha="center", color=GREY)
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
    a.add_patch(Circle(c, 0.42, color=YELLOW, lw=0))
    a.text(*c, "Central\nbank", ha="center", va="center", fontweight="bold")
    return f


# ---------------------------------------------------------------- Part IV

def s1_nz():
    d = [(int(r["year"]), float(r["inflation"])) for r in read("nz_cpi.csv")]
    f, a = chart(2.8)
    for x0, x1, lo, hi in [(1990, 1996, 0, 2), (1996, 2002, 0, 3), (2002, d[-1][0], 1, 3)]:
        a.add_patch(Rectangle((x0, lo), x1 - x0, hi - lo, color=YELLOW, alpha=0.75, lw=0))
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
    for base, group, title, color in [(1.72, [v for n, v in d if n in rich], "rich economies", YELLOW),
                                      (0.5, [v for n, v in d if n not in rich], "emerging economies", INK)]:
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
    a.text(WIDTH / 2, 0.1, "Centre of the inflation target", ha="center", va="center", color=GREY)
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
        dot(a, v, fall(0.2, v), YELLOW, 7, mec=INK)
    a.set(xlim=(0, 8), ylim=(0, 5))
    a.set_yticks(range(6), ["0", "1", "2", "3", "4", "5%"])
    a.set_xticks(range(0, 9, 2), ["0", "2", "4", "6", "8%"])
    a.set_xlabel("Steady growth in output, per year")
    return f


def s4_debt():
    t = np.linspace(0, 30, 200)
    f, a = chart(2.8, right=0.7)
    for infl, c, lw, s in [(-2, BLUE, 2.2, "prices fall 2%"), (0, GREY, 1.1, "prices flat"),
                           (2, INK, 2.2, "prices rise 2%"), (4, GREY, 1.1, "prices rise 4%")]:
        v = 100 * (1 + infl / 100) ** -t
        a.plot(t, v, color=c, lw=lw, clip_on=False)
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
    a.plot([0.25, 1.75, 4.0], [0.95, 0.95, 1.7], color=YELLOW, lw=5, solid_joinstyle="round")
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
    a.add_patch(Rectangle((1.6, base), 0.62, 1.72, color=YELLOW, alpha=0.75, lw=0))
    a.plot(np.r_[left_x, right_x], np.r_[left_y, right_y], color=INK, lw=2)
    u = np.linspace(0, 1, 100)
    start = np.interp(2.75, right_x, right_y)
    a.plot(2.75 + 2.35 * u, start - (start - base - 0.05) * u**1.9, color=RED, lw=2, ls=(0, (4, 2)))
    a.plot([0.15, 5.4], [base, base], color=INK, lw=0.8)
    bold(a, 1.91, 2.45, "Goldilocks rate", ha="center", fontsize=10)
    bold(a, 0.15, 2.25, "Falling prices", color=BLUE)
    a.text(0.15, 1.93, "people wait,\ndebts grow", color=GREY)
    bold(a, 5.4, 2.05, "People still trust the target", ha="right")
    bold(a, 3.95, 0.82, "Trust in the\ntarget has gone", color=RED, ha="center", va="center")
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
        a.add_patch(Rectangle((1.3, y - 0.12), v * 0.8, 0.26, color=YELLOW if i == 0 else "#9a9a9a", lw=0))
        bold(a, 1.3 + v * 0.8 + 0.08, y, f"{v:.1f}%", va="center")
    a.text(1.3, 0.1, "Average growth per year", color=GREY)
    return f


def f16_inflation():
    d = read("growth_by_inflation.csv")
    f, a = chart(2.9, bottom=0.2)
    for i, r in enumerate(d):
        lo, hi, v = float(r["ci_low"]), float(r["ci_high"]), float(r["growth"])
        a.plot([i, i], [lo, hi], color="#9a9a9a", lw=1.4)
        dot(a, i, v, RED if i == len(d) - 1 else INK, 7)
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
        dot(a, x, y, YELLOW if rich else "white", 6, mec=INK, mew=0.9)
    where = {"India": (7, 0, "left"), "Japan": (0, 8, "center"), "Jamaica": (0, 8, "center"),
             "Ghana": (-7, 0, "right"), "Peru": (7, 0, "left"), "United States": (0, -11, "center")}
    for r, x, y in zip(d, g, t):
        if r["name"] in where:
            dx, dy, ha = where[r["name"]]
            a.annotate(r["name"], (x, y), xytext=(dx, dy), textcoords="offset points", ha=ha, va="center",
                       bbox=dict(fc="white", ec="none", pad=0.5), zorder=1.5)
    bold(a, 8.95, start + slope * 9 + 0.22, "actual pattern", ha="right")
    a.text(6.85, 7.25, "target = potential growth", color=GREY, ha="right",
           bbox=dict(fc="white", ec="none", pad=1))
    dot(a, 0.35, 7.75, YELLOW, 6, mec=INK, mew=0.9); a.text(0.55, 7.75, "Rich", va="center")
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
    a.axhline(2, color=YELLOW, lw=5, zorder=1)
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


FIGURES = {n: fn for n, fn in list(globals().items())
           if callable(fn) and len(n) > 3 and n[0] in "fs" and n[1].isdigit()}


def main(names):
    setup()
    for name in names or FIGURES:
        f = FIGURES[name]()
        f.savefig(HERE / f"{name}.pdf", metadata={"CreationDate": None})
        plt.close(f)
    print(f"Drew {len(names or FIGURES)} figures")


if __name__ == "__main__":
    main(sys.argv[1:])
