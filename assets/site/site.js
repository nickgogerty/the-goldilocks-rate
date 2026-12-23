(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  function el(parent, tag, attrs, text) {
    var n = document.createElementNS(NS, tag);
    for (var k in attrs) n.setAttribute(k, attrs[k]);
    if (text != null) n.textContent = text;
    parent.appendChild(n);
    return n;
  }
  function narrow() { return window.innerWidth < 704; }

  /* Links that depend on config.js */
  var cfg = window.SITE || {};
  if (/^https:\/\//.test(cfg.substack || "")) {
    var base = cfg.substack.replace(/\/+$/, "");
    $$("[data-signup]").forEach(function (f) { f.action = base + "/subscribe"; f.hidden = false; });
    $$("[data-no-signup]").forEach(function (n) { n.hidden = true; });
  }
  if (cfg.sample) {
    $$("[data-sample]").forEach(function (a) { a.href = cfg.sample; a.hidden = false; });
    $$("[data-no-sample]").forEach(function (n) { n.hidden = true; });
  }

  /* What $100 in cash still buys */
  function power(rate, years) { return 100 / Math.pow(1 + rate / 100, years); }
  function rateText(r) { return (r < 0 ? "\u2212" : "") + Math.abs(r) + "%"; }
  function drawPower() {
    var svg = $("#power"); if (!svg) return;
    var rate = parseFloat($("#rate").value), small = narrow();
    var W = small ? 360 : 640, H = small ? 300 : 370, L = 44, R = small ? 46 : 60, T = 14, B = 34, Y = 35, max = 210;
    var fs = small ? 14 : 15;
    var x = function (t) { return L + t / Y * (W - L - R); };
    var y = function (v) { return T + (1 - v / max) * (H - T - B); };
    function path(r) { var d = ""; for (var t = 0; t <= Y; t++) d += (t ? "L" : "M") + x(t).toFixed(1) + " " + y(power(r, t)).toFixed(1); return d; }
    svg.setAttribute("viewBox", "0 0 " + W + " " + H);
    svg.textContent = "";
    [0, 50, 100, 150, 200].forEach(function (v) {
      el(svg, "text", { x: L - 8, y: y(v) + 5, "text-anchor": "end", "font-size": fs }, "$" + v);
    });
    el(svg, "line", { x1: L, x2: W - R, y1: y(0), y2: y(0), stroke: "#000", "stroke-width": 1 });
    [0, 10, 20, 35].forEach(function (t) {
      el(svg, "text", { x: x(t), y: H - 8, "text-anchor": t === 0 ? "start" : t === Y ? "end" : "middle", "font-size": fs }, t === 0 ? "Today" : t + " years");
    });
    [-2, 0, 2, 5, 10].forEach(function (r) {
      el(svg, "path", { d: path(r), fill: "none", stroke: "#000", "stroke-width": 1.25 });
      if (Math.abs(power(r, Y) - power(rate, Y)) > 15) el(svg, "text", { x: W - R + 8, y: y(power(r, Y)) + 5, "font-size": fs }, rateText(r));
    });
    el(svg, "path", { d: path(rate), fill: "none", stroke: "#000", "stroke-width": 7, "stroke-linejoin": "round" });
    el(svg, "circle", { cx: x(Y), cy: y(power(rate, Y)), r: 8, fill: "#000" });
    el(svg, "text", { x: W - R + 14, y: y(power(rate, Y)) + 6, "font-size": fs + 3, "font-weight": 700 }, rateText(rate));
    var v = Math.round(power(rate, Y));
    $("#rate-out").textContent = rateText(rate) + " a year";
    $("#rate").setAttribute("aria-valuetext", rateText(rate) + " a year");
    $("#power-says").textContent = rate === 0
      ? "After 35 years at 0%, $100 in cash still buys what $100 buys today."
      : "After 35 years at " + rateText(rate) + ", $100 in cash buys what $" + v + " buys today.";
  }

  /* Every pair against one shared money */
  function drawPairs() {
    var svg = $("#pairs"); if (!svg) return;
    var n = parseInt($("#people").value, 10), small = narrow();
    var W = small ? 320 : 700, H = small ? 700 : 350;
    svg.setAttribute("viewBox", "0 0 " + W + " " + H);
    svg.textContent = "";
    function ring(cx, cy, r) {
      var p = [];
      for (var i = 0; i < n; i++) { var a = -Math.PI / 2 + i * 2 * Math.PI / n; p.push([cx + r * Math.cos(a), cy + r * Math.sin(a)]); }
      return p;
    }
    var r = 125, a = ring(160, 145, r), b = ring(small ? 160 : 540, small ? 495 : 145, r);
    for (var i = 0; i < n; i++) for (var j = i + 1; j < n; j++)
      el(svg, "line", { x1: a[i][0], y1: a[i][1], x2: a[j][0], y2: a[j][1], stroke: "#000", "stroke-width": n > 16 ? 0.5 : 0.9 });
    var c = small ? [160, 495] : [540, 145];
    b.forEach(function (p) { el(svg, "line", { x1: c[0], y1: c[1], x2: p[0], y2: p[1], stroke: "#000", "stroke-width": 1.5 }); });
    a.concat(b).forEach(function (p) { el(svg, "circle", { cx: p[0], cy: p[1], r: 6, fill: "#000", stroke: "#fff", "stroke-width": 2 }); });
    el(svg, "circle", { cx: c[0], cy: c[1], r: 24, fill: "#ffcb05" });
    var pairs = n * (n - 1) / 2;
    [[160, small ? 318 : 322, pairs + " possible pairs"], [c[0], small ? 668 : 322, n + " links to one money"]].forEach(function (t) {
      el(svg, "text", { x: t[0], y: t[1], "text-anchor": "middle", "font-size": 21, "font-weight": 700 }, t[2]);
    });
    $("#people-out").textContent = n + " people";
    $("#people").setAttribute("aria-valuetext", n + " people, " + pairs + " pairs, " + n + " links");
  }

  /* Inflation targets, one dot per economy. Same rows as data/inflation-targets.csv,
     except Ghana at 8%, which is off the scale and named in the caption. */
  var TARGETS = [
    [2, "Canada, Czech Republic, Euro area, Israel*, Japan, New Zealand, Norway, Peru*, South Korea, Sweden, Thailand*, United Kingdom, United States"],
    [2.5, "Australia*, Iceland, Indonesia, Poland, Romania"],
    [3, "Albania, Armenia, Brazil, Chile, Colombia, Costa Rica, Georgia, Hungary, Mexico, Philippines, Serbia, South Africa"],
    [3.5, "Mauritius, Paraguay"],
    [4, "Dominican Republic, Guatemala, India, Russia"],
    [4.5, "Uruguay"],
    [5, "Jamaica*, Kazakhstan, Kenya, Moldova, Mongolia, Sri Lanka, Turkey, Uganda, Ukraine, Uzbekistan"]
  ];
  function drawTargets() {
    var svg = $("#targets"); if (!svg) return;
    var small = narrow(), W = small ? 350 : 1160;
    var L = small ? 20 : 26, R = small ? 20 : 126, H = small ? 330 : 440, base = H - 46;
    var x = function (v) { return L + (v - 2) / 3 * (W - L - R); };
    var step = small ? 21 : 27, rad = small ? 8.5 : 9;
    svg.setAttribute("viewBox", "0 0 " + W + " " + H);
    svg.textContent = "";
    el(svg, "line", { x1: L - 14, x2: W - R + 14, y1: base, y2: base, stroke: "#000" });
    [2, 2.5, 3, 3.5, 4, 4.5, 5].forEach(function (v) {
      el(svg, "text", { x: x(v), y: base + 26, "text-anchor": "middle", "font-size": small ? 15 : 17, "font-weight": v === 2 ? 700 : 400 }, v + "%");
    });
    TARGETS.forEach(function (t) {
      t[1].split(", ").forEach(function (name, i) {
        var cy = base - step * (i + 0.65);
        el(svg, "circle", { cx: x(t[0]), cy: cy, r: rad, fill: t[0] === 2 ? "#ffcb05" : "#000", stroke: "#000", "stroke-width": t[0] === 2 ? 2 : 0 });
        if (!small) el(svg, "text", { x: x(t[0]) + 16, y: cy + 5.5, "font-size": 16 }, name);
      });
      if (small) {
        var n = t[1].split(", ").length;
        el(svg, "text", { x: x(t[0]), y: base - step * (n + 0.65) + 2, "text-anchor": "middle", "font-size": 15, "font-weight": 700 }, n);
      }
    });
  }
  function fillTargetTable() {
    var body = $("#targets-table tbody"); if (!body) return;
    TARGETS.forEach(function (t) {
      var tr = document.createElement("tr"), a = document.createElement("th"), b = document.createElement("td");
      a.scope = "row"; a.textContent = t[0] + "%"; b.textContent = t[1]; tr.appendChild(a); tr.appendChild(b); body.appendChild(tr);
    });
  }

  /* Time for prices to double, in hours */
  var DOUBLE = [["Hungary, July 1946", 15, "15 hours"], ["Zimbabwe, November 2008", 24.7, "25 hours"], ["Yugoslavia, January 1994", 33.8, "34 hours"], ["Germany, October 1923", 88.8, "3.7 days"], ["Greece, October 1944", 102.5, "4.3 days"]];
  function drawDouble() {
    var svg = $("#double"); if (!svg) return;
    var small = narrow(), W = small ? 340 : 640, row = small ? 56 : 58, scale = (W - 90) / 102.5;
    svg.setAttribute("viewBox", "0 0 " + W + " " + (row * DOUBLE.length));
    svg.textContent = "";
    DOUBLE.forEach(function (d, i) {
      el(svg, "text", { x: 0, y: i * row + 16, "font-size": 16 }, d[0]);
      el(svg, "rect", { x: 0, y: i * row + 25, width: d[1] * scale, height: 16, fill: "#c01a1a" });
      el(svg, "text", { x: d[1] * scale + 9, y: i * row + 39, "font-size": 16, "font-weight": 700 }, d[2]);
    });
  }

  function all() { drawPower(); drawPairs(); drawTargets(); drawDouble(); }
  if ($("#rate")) $("#rate").addEventListener("input", drawPower);
  if ($("#people")) $("#people").addEventListener("input", drawPairs);
  fillTargetTable();
  all();
  var was = narrow();
  window.addEventListener("resize", function () { if (narrow() !== was) { was = narrow(); all(); } });
})();
