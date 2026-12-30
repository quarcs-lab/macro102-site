/* gmdcore.js — the GMD Snapshots logic, with no DOM: state and URL, the charts, the table and the Python code.
   Generated into macro102-site/apps/gmd-snapshots/ by /write-gmd-snapshots (do not edit there; adapted from
   the WEO Snapshots' weocore.js). The page (app.js) and the tests (check_code.cjs, in Node) share it, so the
   code a reader copies is checked against the very charts the page draws. */
(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.GmdCore = factory();
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  // ---- constants --------------------------------------------------------------------------------
  var BLUE = "#16528c", GREEN = "#7fb23a", ORANGE = "#c4651a", GRAY = "#8a96a3";
  var SINGLE = [BLUE, GREEN, ORANGE];                     // one country: the colors of its 1-3 series
  // one color per compared country (all have hand-picked dark versions in plotly-theme.html)
  var COMPARE = [BLUE, ORANGE, "#008070", "#8e5ea2", "#e0a33b"];
  var MAX_COUNTRIES = COMPARE.length;
  var NONE = "NONE";                                     // no reference line
  var PROJ = "GMD projection";
  var MIN_SPAN = 5;                                      // the shortest range of years
  var FONT = "Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif";
  // the light look of the book's charts (plotly_white); plotly-theme.html recolors it in dark mode
  var RULE = "#ebf0f8";
  var TEMPLATE = { layout: {
    paper_bgcolor: "#ffffff", plot_bgcolor: "#ffffff", font: { color: "#2a3f5f", family: FONT, size: 12 },
    xaxis: { gridcolor: RULE, linecolor: RULE, zerolinecolor: RULE, ticks: "", automargin: true },
    yaxis: { gridcolor: RULE, linecolor: RULE, zerolinecolor: RULE, ticks: "", automargin: true },
    hoverlabel: { font: { family: FONT } }
  } };

  // ---- data access ------------------------------------------------------------------------------
  // db.data[iso][variable] = [first year, its value, the next year's, ...] (null where missing)
  function Gmd(db, panels, defaults) {
    this.db = db;
    this.panels = panels;
    this.byId = {};
    this.series = {};
    this.defaultBench = (defaults && defaults.benchmark) || "USA";
    this.startYear = db.start || db.first;                 // the charts' default first year (countries.yaml)
    var self = this;
    panels.forEach(function (p) {
      self.byId[p.id] = p;
      p.series.forEach(function (s) { self.series[s.var] = s; });
    });
    this.names = {};
    this.info = {};
    db.countries.forEach(function (c) { self.names[c.iso3] = c.name; self.info[c.iso3] = c; });
  }

  Gmd.prototype.years = function (st) {
    var out = [];
    for (var y = st.start; y <= st.end; y++) out.push(y);
    return out;
  };
  Gmd.prototype.lastActual = function (iso, v) {
    var l = (this.db.last_actual[iso] || {})[v];
    return l === undefined ? null : l;
  };
  Gmd.prototype.value = function (iso, v, year) {
    var a = (this.db.data[iso] || {})[v];
    if (!a || year < a[0] || year > a[0] + a.length - 2) return null;
    var x = a[1 + year - a[0]];
    return x === undefined ? null : x;
  };
  // the values of one variable over [start, end] (numbers and nulls), without the projections if they are
  // switched off
  Gmd.prototype.column = function (iso, v, st) {
    var self = this, la = this.lastActual(iso, v);
    return this.years(st).map(function (y) {
      var x = self.value(iso, v, y);
      if (x === null) return null;
      return !st.proj && la !== null && y > la ? null : x;
    });
  };
  // the latest actual value of a variable (in the years shown, or over all years), with its year
  Gmd.prototype.latest = function (iso, v, st) {
    var a = (this.db.data[iso] || {})[v], la = this.lastActual(iso, v);
    if (!a) return null;
    var hi = Math.min(st ? st.end : this.db.last, la === null ? this.db.last : la);
    var lo = Math.max(st ? st.start : a[0], a[0]);
    for (var y = hi; y >= lo; y--) {
      var x = this.value(iso, v, y);
      if (x !== null) return { value: x, year: y };
    }
    return null;
  };
  Gmd.prototype.name = function (iso) { return this.names[iso] || iso; };

  // ---- state and URL ----------------------------------------------------------------------------
  // state = {countries: [code...], bench: code | "NONE", start, end, auto: bool, proj: bool,
  //          show: {panel: series index}, focus: panel id or null}
  // auto: the years follow the countries shown, from the default first year (db.start, 1800) or the first
  // year of any of their series if that is later, to the last year of the data; moving the years turns it
  // off ("default years" turns it on again).
  Gmd.prototype.defaults = function (iso) {
    var st = { countries: [iso], bench: this.defaultBench, start: this.db.first, end: this.db.last, auto: true,
               proj: true, show: {}, focus: null };
    return this.fit(st);
  };
  Gmd.prototype.firstYear = function (countries) {
    var self = this, ys = countries.map(function (c) { return (self.info[c] || {}).first || self.db.first; });
    return Math.min.apply(null, ys);
  };
  Gmd.prototype.fit = function (st) {
    if (st.auto) {
      st.start = Math.min(Math.max(this.firstYear(st.countries), this.startYear), this.db.last - MIN_SPAN);
      st.end = this.db.last;
    }
    return st;
  };
  Gmd.prototype.parse = function (text, fallback) {
    var self = this, st = this.defaults(fallback);
    text = String(text || "").replace(/^[#?]/, "");
    if (!text) return st;
    if (/^[A-Za-z]{3}$/.test(text) && this.db.data[text.toUpperCase()]) text = "c=" + text;   // #KOR
    text.split("&").forEach(function (part) {
      var kv = part.split("="), k = kv[0], v = decodeURIComponent(kv.slice(1).join("=") || "");
      if (k === "c") {
        var list = v.toUpperCase().split(",").filter(function (c) { return self.db.data[c]; });
        list = list.filter(function (c, i) { return list.indexOf(c) === i; }).slice(0, MAX_COUNTRIES);
        if (list.length) st.countries = list;
      } else if (k === "b") {
        v = v.toUpperCase();
        if (v === NONE || self.db.data[v]) st.bench = v;
      } else if (k === "y") {
        var m = v.match(/^(\d{4})-(\d{4})$/);
        if (m) {
          var a = Math.max(self.db.first, +m[1]), b = Math.min(self.db.last, +m[2]);
          if (a + MIN_SPAN <= b) { st.start = a; st.end = b; st.auto = false; }
        }
      } else if (k === "f") {
        st.proj = v !== "0";
      } else if (k === "s") {
        v.split(",").forEach(function (pair) {
          var q = pair.split(":"), id = q[0], i = parseInt(q[1], 10);
          if (self.byId[id] && i > 0 && i < self.byId[id].series.length) st.show[id] = i;
        });
      } else if (k === "p" && self.byId[v]) {
        st.focus = v;
      }
    });
    return this.fit(st);
  };
  Gmd.prototype.format = function (st) {
    var parts = ["c=" + st.countries.join(",")];
    if (st.bench !== this.defaultBench) parts.push("b=" + st.bench);
    if (!st.auto) parts.push("y=" + st.start + "-" + st.end);
    if (!st.proj) parts.push("f=0");
    var show = Object.keys(st.show).filter(function (id) { return st.show[id] > 0; });
    if (show.length) parts.push("s=" + show.map(function (id) { return id + ":" + st.show[id]; }).join(","));
    if (st.focus) parts.push("p=" + st.focus);
    return parts.join("&");
  };

  // ---- what a panel shows -----------------------------------------------------------------------
  // the reference line: the benchmark, unless there is none, it is one of the countries shown, or the panel
  // has none (p.benchmark false: the exchange rate, whose units differ across countries)
  Gmd.prototype.reference = function (st, p) {
    if (p && p.benchmark === false) return null;
    return st.bench !== NONE && st.countries.indexOf(st.bench) < 0 ? st.bench : null;
  };
  // the series drawn: all of them for one country, the chosen one when comparing
  Gmd.prototype.seriesShown = function (p, st) {
    if (st.countries.length === 1) return p.series.map(function (s, i) { return i; });
    var i = st.show[p.id] || 0;
    return [i < p.series.length ? i : 0];
  };
  Gmd.prototype.unit = function (p, i) { return i === 1 && p.axis2 ? p.axis2 : p.unit; };
  // the first projected year of the first country's real GDP growth, over the years shown: the light band of
  // every chart (null: none)
  Gmd.prototype.band = function (st) {
    if (!st.proj) return null;
    var iso = st.countries[0], g = this.column(iso, "growth", st), x = this.years(st);
    var la = this.lastActual(iso, "growth");
    for (var k = 0; k < x.length; k++) if (g[k] !== null && la !== null && x[k] > la) return x[k];
    return null;
  };
  // the mean of the first country's real GDP growth over the years shown (the growth panel's dashed line)
  Gmd.prototype.average = function (iso, st) {
    var g = this.column(iso, "growth", st).filter(function (v) { return v !== null; });
    if (!g.length) return null;
    return g.reduce(function (a, b) { return a + b; }, 0) / g.length;
  };
  function fmt(v, d) {
    if (v === null || v === undefined || !isFinite(v)) return "n/a";
    return v.toLocaleString("en-US", { minimumFractionDigits: d, maximumFractionDigits: d });
  }
  // a series' value as text: fixed decimals, or significant digits (s.sig) for the exchange rate, whose
  // values run from 1e-16 to millions
  function fmtSeries(v, s) {
    if (!s.sig) return fmt(v, s.decimals);
    if (v === null || v === undefined || !isFinite(v)) return "n/a";
    if (v !== 0 && Math.abs(v) < 1e-3) return v.toExponential(s.sig - 1).replace("e", "×10^");
    return v.toLocaleString("en-US", { maximumSignificantDigits: s.sig });
  }
  Gmd.prototype.fmt = fmt;
  Gmd.prototype.fmtSeries = fmtSeries;
  Gmd.prototype.hoverFormat = function (s) { return s.sig ? "." + s.sig + "~g" : ",." + s.decimals + "f"; };
  Gmd.prototype.latestText = function (iso, s, st) {
    var l = this.latest(iso, s.var, st);
    return l ? fmtSeries(l.value, s) + " in " + l.year : "n/a";
  };

  // one line split in its actual part (solid) and its projected part (dotted). The projected part starts at
  // the last actual year, so the two parts join (the Python code repeats that row the same way).
  Gmd.prototype.parts = function (iso, v, st) {
    var y = this.column(iso, v, st), x = this.years(st), la = this.lastActual(iso, v);
    var actual = y.map(function (val, k) { return la === null || x[k] <= la ? val : null; });
    var proj = y.map(function (val, k) { return st.proj && la !== null && x[k] >= la ? val : null; });
    return { x: x, actual: actual, proj: proj };
  };

  function andList(xs) {
    return xs.length < 2 ? xs.join("") : xs.slice(0, -1).join(", ") + " and " + xs[xs.length - 1];
  }

  // ---- the chart --------------------------------------------------------------------------------
  // -> {data, layout, title, unit, empty}: a Plotly figure plus the panel's title (with the latest actual
  //    values) and unit line for the card header.
  Gmd.prototype.figure = function (p, st) {
    var self = this, single = st.countries.length === 1, shown = this.seriesShown(p, st);
    var traces = [], shapes = [], annotations = [], titleParts = [];
    var dual = single && p.axis2 && p.series.length > 1;
    function line(iso, s, name, color, axis, hoverName) {
      var parts = self.parts(iso, s.var, st), h = self.hoverFormat(s);
      [["actual", parts.actual, "solid"], [PROJ, parts.proj, "dot"]].forEach(function (q, k) {
        traces.push({
          type: "scatter", mode: "lines", x: parts.x, y: q[1], name: name, legendgroup: name,
          showlegend: k === 0, yaxis: axis || "y",
          line: { color: color, width: 2.2, dash: q[2] }, connectgaps: false,
          hovertemplate: "%{y:" + h + "}<extra>" + hoverName + (k ? " (GMD projection)" : "") + "</extra>"
        });
      });
    }
    if (single) {
      var iso = st.countries[0];
      shown.forEach(function (i) {
        var s = p.series[i];
        line(iso, s, s.label, dual ? [BLUE, ORANGE][i] : SINGLE[i], dual && i === 1 ? "y2" : "y", s.label);
        titleParts.push(s.label + " (" + self.latestText(iso, s, st) + ")");
      });
      if (p.average) {
        var avg = this.average(iso, st);
        titleParts = [p.series[0].label + " (average is " + fmt(avg, 1) + ")"];
        if (avg !== null) shapes.push(hline(avg, GREEN, "dash"));
      }
    } else {
      var s0 = p.series[shown[0]];
      st.countries.forEach(function (iso, k) {
        line(iso, s0, self.name(iso) + " (" + self.latestText(iso, s0, st) + ")", COMPARE[k % COMPARE.length],
             "y", self.name(iso));
      });
      titleParts.push(s0.label);
    }
    // the gray reference line: the benchmark's first series shown, actual and projected years together
    var ref = this.reference(st, p);
    if (ref) {
      var rs = p.series[shown[0]];
      traces.push({
        type: "scatter", mode: "lines", x: this.years(st), y: this.column(ref, rs.var, st), name: this.name(ref),
        line: { color: GRAY, width: 1.6 }, connectgaps: false,
        hovertemplate: "%{y:" + this.hoverFormat(rs) + "}<extra>" + this.name(ref) + "</extra>"
      });
    }
    if (p.zero) shapes.push(hline(0, GRAY, "dot"));
    var proj = this.band(st);
    if (proj !== null) {
      shapes.push(band(proj - 0.5, st.end + 0.5, 0.08));
      annotations.push({ text: "GMD projections", showarrow: false, xref: "x", yref: "paper",
                         x: st.end + 0.5, xanchor: "right", y: 1, yanchor: "top",
                         font: { size: 10, color: GRAY } });
    }
    var main = traces.filter(function (t) { return t.line.color !== GRAY; });
    var empty = main.every(function (t) { return t.y.every(function (v) { return v === null; }); });
    var leftLog = (shown.length === 1 || dual) && p.series[shown[0]].log;
    var layout = {
      template: TEMPLATE, height: 330, autosize: true,
      margin: { l: 10, r: dual ? 10 : 16, t: traces.length > 2 ? 34 : 12, b: 36 },
      font: { family: FONT, size: 12 },
      hovermode: "x unified",
      showlegend: traces.length > 2,
      legend: { orientation: "h", x: 0, xanchor: "left", y: 1.02, yanchor: "bottom", font: { size: 11 } },
      xaxis: { range: [st.start - 0.5, st.end + 0.5], showgrid: false, fixedrange: false },
      // the unit is in the card header; only a two-axis chart names its axes (one series each)
      yaxis: { title: { text: dual ? p.series[0].label : "", font: { size: 11 } }, type: leftLog ? "log" : "linear" },
      shapes: shapes, annotations: annotations
    };
    if (dual) {
      layout.yaxis.title.font.color = BLUE;
      layout.yaxis.tickfont = { color: BLUE };
      layout.yaxis2 = { title: { text: p.series[1].label, font: { size: 11, color: ORANGE } }, tickfont: { color: ORANGE },
                        overlaying: "y", side: "right", showgrid: false, automargin: true,
                        type: p.series[1].log ? "log" : "linear" };
    }
    // ratio scales: label 1, 2 and 5 of each decade when the lines span up to four decades (Plotly would
    // label every digit there); wider spans (hyperinflations) keep Plotly's powers of ten
    [["yaxis", "y"], ["yaxis2", "y2"]].forEach(function (a) {
      if (!layout[a[0]] || layout[a[0]].type !== "log") return;
      var lo = Infinity, hi = -Infinity;
      traces.forEach(function (t) {
        if ((t.yaxis || "y") !== a[1]) return;
        t.y.forEach(function (v) { if (v > 0) { lo = Math.min(lo, v); hi = Math.max(hi, v); } });
      });
      if (hi > 0 && Math.log10(hi / lo) <= 4) layout[a[0]].dtick = "D2";
    });
    if (empty) {
      layout.annotations = [{ text: this.emptyText(p, st), showarrow: false, xref: "paper", yref: "paper",
                              x: 0.5, y: 0.5, font: { size: 13, color: GRAY } }];
      layout.shapes = [];
      layout.yaxis.type = "linear";
      delete layout.yaxis.dtick;
      layout.yaxis.showticklabels = false;
    }
    var units = shown.map(function (i) { return self.unit(p, i); });
    var unitLine = units.filter(function (u, k) { return units.indexOf(u) === k; }).join(" · ");
    if (leftLog) unitLine += " · ratio scale" + (dual ? " (left)" : "");
    if (dual && p.series[1].log) unitLine += " · ratio scale (right)";
    return { data: traces, layout: layout, title: single ? andList(titleParts) : titleParts[0], unit: unitLine,
             empty: empty };
  };
  Gmd.prototype.emptyText = function (p, st) {
    var self = this, who = st.countries.map(function (c) { return self.name(c); }).join(", ");
    return "No " + p.title.toLowerCase() + " data for " + who + " in " + st.start + "–" + st.end;
  };
  function hline(y, color, dash) {
    return { type: "line", xref: "paper", x0: 0, x1: 1, yref: "y", y0: y, y1: y,
             line: { color: color, width: 1.5, dash: dash } };
  }
  function band(x0, x1, opacity) {
    return { type: "rect", xref: "x", x0: x0, x1: x1, yref: "paper", y0: 0, y1: 1, fillcolor: GRAY,
             opacity: opacity, line: { width: 0 }, layer: "below" };
  }

  // ---- the latest-values table ------------------------------------------------------------------
  // -> {years: [current year, next year], rows: [{panel, id, label, unit, cells: [[{text, year, proj}...] per
  //    country]}]}: each panel's main series, its latest actual value and the GMD's numbers for the release's
  //    year and the next
  Gmd.prototype.table = function (st) {
    var self = this, y0 = this.db.release.year, years = st.proj ? [y0, y0 + 1] : [];
    var rows = [];
    this.panels.forEach(function (p, k) {
      var s = p.series[0];
      rows.push({
        panel: k + 1, id: p.id, label: s.label, unit: self.unit(p, 0),
        cells: st.countries.map(function (iso) {
          var l = self.latest(iso, s.var), la = self.lastActual(iso, s.var);
          var out = [{ text: l ? fmtSeries(l.value, s) : "–", year: l ? l.year : null, proj: false }];
          years.forEach(function (y) {
            var v = self.value(iso, s.var, y);
            out.push({ text: v === null ? "–" : fmtSeries(v, s), proj: v !== null && la !== null && y > la });
          });
          return out;
        })
      });
    });
    return { years: years, rows: rows };
  };

  // ---- the Python code --------------------------------------------------------------------------
  function q(s) { return '"' + String(s).replace(/\\/g, "\\\\").replace(/"/g, '\\"') + '"'; }
  function list(xs) { return "[" + xs.map(q).join(", ") + "]"; }
  // a comment wrapped at 88 characters
  function comment(text) {
    var lines = [], line = "#";
    String(text).split(" ").forEach(function (w) {
      if ((line + " " + w).length > 88 && line !== "#") { lines.push(line); line = "#"; }
      line += " " + w;
    });
    return lines.concat([line]).join("\n");
  }
  // a px.line call, one keyword argument per line (the book's style for long calls); an argument given as
  // [name, [[key, value]...]] is a dict, written on one line or, when that is too long, one item per line
  function pxLine(target, frame, args) {
    var lines = [target + " = px.line(", "    " + frame + ","];
    args.forEach(function (a) {
      if (typeof a === "string") { lines.push("    " + a + ","); return; }
      var items = a[1].map(function (kv) { return q(kv[0]) + ": " + (kv[2] ? kv[1] : q(kv[1])); });
      var one = "    " + a[0] + "={" + items.join(", ") + "},";
      if (one.length <= 88) { lines.push(one); return; }
      lines.push("    " + a[0] + "={");
      items.forEach(function (it) { lines.push("        " + it + ","); });
      lines.push("    },");
    });
    return lines.concat([")"]).join("\n");
  }
  var ORDER = ["category_orders", [["status", '["actual", "' + PROJ + '"]', true]]];

  // the call that builds a variable from the GMD (Step 3): series("infl"), series("rGDP", "growth",
  // change=True), series("nGDP_USD", "GDP_USD_bn", scale=1000)
  Gmd.prototype.seriesCall = function (v) {
    var s = this.series[v], args = [q(s.code)];
    if (s.var !== s.code || s.change || s.scale) args.push(q(s.var));
    if (s.change) args.push("change=True");
    if (s.scale) args.push("scale=" + s.scale);
    return "series(" + args.join(", ") + ")";
  };

  // the steps of one panel: [{comment, code}] (numbered by the caller)
  Gmd.prototype.panelSteps = function (p, st) {
    var single = st.countries.length === 1, shown = this.seriesShown(p, st);
    var vars = shown.map(function (i) { return p.series[i].var; });
    var dual = single && p.axis2 && vars.length > 1, ref = this.reference(st, p);
    var tail = (ref ? "add_reference(fig, " + q(vars[0]) + ")\n" : "") + "shade(fig)\nfig.show()";
    var steps = [];
    if (dual) {
      var s0 = p.series[0], s1 = p.series[1];
      steps.push({ comment: "draw " + s0.label + ", then add " + s1.label + " on a second y-axis " +
                            "(dotted: GMD projections)",
                   code: "rows = pick(" + list(vars) + ")\n" +
                         pxLine("fig", "rows[rows[\"variable\"] == " + q(s0.var) + "]", ["x=\"year\"", "y=\"value\"",
                           "line_dash=\"status\"", ORDER, s0.log ? "log_y=True" : null, "title=" + q(p.title),
                           ["labels", [["value", this.unit(p, 0)], ["status", ""]]]].filter(Boolean)) + "\n" +
                         pxLine("right", "rows[rows[\"variable\"] == " + q(s1.var) + "]", ["x=\"year\"", "y=\"value\"",
                           "line_dash=\"status\"", ORDER]) + "\n" +
                         "right.update_traces(yaxis=\"y2\", line_color=\"" + ORANGE + "\", showlegend=False)\n" +
                         "fig.add_traces(right.data)\n" +
                         "fig.update_layout(\n    yaxis2=dict(\n        title=" + q(s1.label) + ",\n" +
                         "        overlaying=\"y\",\n        side=\"right\",\n" +
                         (s1.log ? "        type=\"log\",\n" : "") + "    ),\n)\n" + tail });
      return steps;
    }
    var title = single ? p.title : p.series[shown[0]].label;
    var args = ["x=\"year\"", "y=\"value\"", single && vars.length > 1 ? "color=\"variable\"" : null,
                single ? null : "color=\"country\"", "line_dash=\"status\"", ORDER,
                p.series[shown[0]].log ? "log_y=True" : null].filter(Boolean);
    var code = "rows = pick(" + list(vars) + ")\n";
    if (single && p.average) {
      steps.push({ comment: "the average growth rate over the years shown (the mean of the yearly rates)",
                   code: "avg = growth[\"value\"].mean()" });
      args.push("title=f\"" + p.title + " (average is {avg:.1f})\"");
      args.push(["labels", [["value", this.unit(p, 0)], ["status", ""]]]);
      steps.push({ comment: "draw the yearly growth rates (dotted: GMD projections) and their average (dashed)",
                   code: code + pxLine("fig", "rows", args) + "\nfig.add_hline(y=avg, line_dash=\"dash\")\n" + tail });
      return steps;
    }
    args.push("title=" + q(title));
    args.push(["labels", [["value", this.unit(p, shown[0])], ["status", ""]].concat(
      single && vars.length > 1 ? [["variable", ""]] : [])]);
    var what = !single ? "one line per country" : vars.length === 1 ? "the chart" :
               vars.length === 2 ? "the two series" : "the " + vars.length + " series";
    steps.push({ comment: "draw " + what + " (dotted: GMD projections)" + (ref ? ", with the benchmark in gray" : ""),
                 code: code + pxLine("fig", "rows", args) + "\n" + tail });
    return steps;
  };

  // the shared steps 1-5 (reading the GMD, the choices, the variables, the years kept, the helpers)
  Gmd.prototype.header = function (st, panels, title) {
    var self = this, ref = this.reference(st);
    var usesRef = ref && panels.some(function (p) { return self.reference(st, p); });
    var who = st.countries.map(function (c) { return self.name(c); }).join(", ");
    // the variables of these panels, and real GDP growth (the projection band of every chart)
    var vars = ["growth"];
    panels.forEach(function (p) {
      self.seriesShown(p, st).forEach(function (i) {
        if (vars.indexOf(p.series[i].var) < 0) vars.push(p.series[i].var);
      });
    });
    var rel = this.db.release.name;
    var out = [comment("GMD Snapshots: " + title),
               "# Data: the Global Macro Database (Müller, Xu, Lehbib and Chen 2025), release " + rel + ",",
               "# www.globalmacrodata.com, free for academic use (please cite it). Code prepared for",
               "# the book \"Intermediate Macroeconomics: An Interactive Data Science Approach\"",
               "%pip install -q global_macro_data",
               "import pandas as pd", "import plotly.express as px",
               "from global_macro_data import gmd", "",
               "# Step 1: read the Global Macro Database (the first run downloads it, about 60 MB)",
               "gmd_data = gmd(version=" + q(rel) + ", fast=True)",
               "gmd_data = gmd_data.sort_values([\"ISO3\", \"year\"])", "",
               "# Step 2: your choices (change them and run the cell again)",
               comment("(" + who + ")"),
               "COUNTRIES = " + list(st.countries) + "  # three-letter country codes (ISO3)"];
    if (usesRef) out.push("BENCHMARK = " + q(ref) + "  # the gray reference line: any country code");
    out.push("START, END = " + st.start + ", " + st.end + "  # first and last year",
             "SHOW_PROJECTIONS = " + (st.proj ? "True" : "False") + "  # False hides the GMD's projections", "",
             "",
             "# Step 3: the chart's variables, one row per country, year and variable",
             "def series(code, variable=None, change=False, scale=1):",
             "    \"\"\"One GMD series as rows, with the status of each value.",
             "",
             "    change=True gives its yearly percent change; scale divides it (1000 turns",
             "    millions into billions). The GMD flags each projected value with a 1 in",
             "    forecast_<code>; the last actual year is the last year without the flag.",
             "    \"\"\"",
             "    rows = gmd_data[[\"ISO3\", \"countryname\", \"year\"]].copy()",
             "    if change:",
             "        by_country = gmd_data.groupby(\"ISO3\")[code]",
             "        rows[\"value\"] = 100 * by_country.pct_change(fill_method=None)",
             "    else:",
             "        rows[\"value\"] = gmd_data[code] / scale",
             "    rows[\"projected\"] = gmd_data[\"forecast_\" + code] == 1",
             "    rows = rows.dropna(subset=[\"value\"])",
             "    first = rows.groupby(\"ISO3\")[\"year\"].transform(\"min\")",
             "    last = rows[~rows[\"projected\"]].groupby(\"ISO3\")[\"year\"].max()",
             "    rows[\"last_actual\"] = rows[\"ISO3\"].map(last).fillna(first - 1)",
             "    rows[\"status\"] = \"actual\"",
             "    rows.loc[rows[\"year\"] > rows[\"last_actual\"], \"status\"] = \"" + PROJ + "\"",
             "    rows = rows.rename(columns={\"ISO3\": \"iso3\", \"countryname\": \"country\"})",
             "    return rows.assign(variable=variable or code)", "", "",
             "df = pd.concat([");
    vars.forEach(function (v) { out.push("    " + self.seriesCall(v) + ","); });
    out.push("])", "",
             "# Step 4: keep the chosen years (and drop the projections if you hide them)",
             "data = df[df[\"year\"].between(START, END)]",
             "if not SHOW_PROJECTIONS:",
             "    data = data[data[\"status\"] == \"actual\"]", "",
             "# Step 5: the helpers that every chart uses",
             "def pick(variables):",
             "    \"\"\"The rows of these variables for the chosen countries.",
             "",
             "    The last actual year is repeated as a projection, so that the solid (actual)",
             "    and dotted (projected) parts of each line join.",
             "    \"\"\"",
             "    rows = data[data[\"iso3\"].isin(COUNTRIES) & data[\"variable\"].isin(variables)]",
             "    if SHOW_PROJECTIONS:",
             "        edge = rows[rows[\"year\"] == rows[\"last_actual\"]]",
             "        rows = pd.concat([rows, edge.assign(status=\"" + PROJ + "\")])",
             "    return rows.sort_values(\"year\")", "", "",
             "# the real GDP growth of the first country, and the years the GMD projects",
             "growth = data[(data[\"iso3\"] == COUNTRIES[0]) & (data[\"variable\"] == \"growth\")]",
             "projected = growth.loc[growth[\"status\"] != \"actual\", \"year\"]", "", "",
             "def shade(fig):",
             "    \"\"\"A light gray band over the years of the GMD's projections.\"\"\"",
             "    if len(projected):",
             "        fig.add_vrect(x0=projected.min() - 0.5, x1=END + 0.5, fillcolor=\"gray\",",
             "                      opacity=0.08, line_width=0, annotation_text=\"GMD projections\")");
    if (usesRef) {
      out.push("", "",
               "def add_reference(fig, variable):",
               "    \"\"\"Add the benchmark's line (gray) to a chart.\"\"\"",
               "    ref = data[(data[\"iso3\"] == BENCHMARK) & (data[\"variable\"] == variable)]",
               "    fig.add_scatter(x=ref[\"year\"], y=ref[\"value\"], name=BENCHMARK, line_color=\"gray\")");
    }
    return out.join("\n");
  };
  // the code of one panel, ready to paste into an empty Colab notebook
  Gmd.prototype.panelCode = function (p, st) {
    var n = 5;
    return this.header(st, [p], p.title) + "\n\n\n" + this.panelSteps(p, st).map(function (s) {
      n += 1;
      return comment("Step " + n + ": " + s.comment) + "\n" + s.code;
    }).join("\n\n") + "\n";
  };
  // the code of the whole snapshot: steps 1-5 once, then every panel
  Gmd.prototype.snapshotCode = function (st) {
    var self = this;
    var who = st.countries.map(function (c) { return self.name(c); }).join(", ");
    var blocks = this.panels.map(function (p, k) {
      var steps = self.panelSteps(p, st);
      return "# ---- Panel " + (k + 1) + ": " + p.title + " ----\n" + steps.map(function (s, j) {
        return comment((k + 1) + "." + (j + 1) + ": " + s.comment) + "\n" + s.code;
      }).join("\n\n");
    });
    return this.header(st, this.panels, who) + "\n\n\n" + blocks.join("\n\n") + "\n";
  };

  // ---- the CSV download (the rows of gmd_snapshots.csv for the countries and years shown) ---------
  Gmd.prototype.csv = function (st) {
    var self = this, x = this.years(st);
    var rows = ["iso3,country,year,variable,value,status,last_actual"];
    st.countries.forEach(function (iso) {
      var name = self.name(iso);
      if (/[",]/.test(name)) name = '"' + name.replace(/"/g, '""') + '"';
      self.db.variables.forEach(function (v) {
        var y = self.column(iso, v, st), la = self.lastActual(iso, v);
        x.forEach(function (year, k) {
          if (y[k] === null) return;
          rows.push([iso, name, year, v, y[k], la !== null && year > la ? PROJ : "actual", la].join(","));
        });
      });
    });
    return rows.join("\n") + "\n";
  };

  return { Gmd: Gmd, MAX_COUNTRIES: MAX_COUNTRIES, NONE: NONE, PROJ: PROJ, fmt: fmt };
});
