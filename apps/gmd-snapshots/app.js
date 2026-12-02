/* app.js — the GMD Snapshots page: controls, the latest-values table, the 16 charts, the code boxes and the URL.
   Generated into macro102-site/apps/gmd-snapshots/ by /write-gmd-snapshots (do not edit there; adapted from
   the WEO Snapshots page). The logic (charts, table, Python code, URL) is in gmdcore.js; this file only wires
   it to the page.
   Charts are always drawn with Plotly.newPlot: the book's plotly-theme.html wraps it to keep the light
   figure and recolor it in dark mode (Plotly.react would bypass that). */
(function () {
  "use strict";
  var COLAB = "https://colab.research.google.com/notebooks/empty.ipynb";
  var root = document.getElementById("snap-app");
  if (!root) return;
  var panels = JSON.parse(document.getElementById("snap-panels").textContent);
  var core, state, db;

  function $(id) { return document.getElementById(id); }
  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }
  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }

  // ---- Python highlighting with Quarto's classes (the book's code colors, light and dark) ---------
  var KEYWORDS = /^(import|as|from|def|return|for|in|if|else|and|or|not|with|lambda)$/;
  function highlight(code) {
    var re = /(#[^\n]*)|("""[\s\S]*?"""|f?"(?:[^"\\\n]|\\.)*")|(\b\d+(?:\.\d+)?\b)|(\b[A-Za-z_][A-Za-z_0-9]*\b)|([\s\S])/g, m, out = "";
    while ((m = re.exec(code))) {
      if (m[1]) out += '<span class="co">' + esc(m[1]) + "</span>";
      else if (m[2]) out += '<span class="st">' + esc(m[2]) + "</span>";
      else if (m[3]) out += '<span class="dv">' + m[3] + "</span>";
      else if (m[4]) {
        var w = m[4], next = code.charAt(re.lastIndex);
        if (w === "import" || w === "as") out += '<span class="im">' + w + "</span>";
        else if (KEYWORDS.test(w)) out += '<span class="kw">' + w + "</span>";
        else if (w === "None" || w === "True" || w === "False") out += '<span class="va">' + w + "</span>";
        else if (next === "(") out += '<span class="fu">' + w + "</span>";
        else out += w;
      } else out += esc(m[5]);
    }
    return out;
  }

  // ---- clipboard and files ------------------------------------------------------------------------
  function copyText(text, button) {
    function done(ok) {
      var old = button.dataset.label || button.textContent;
      button.dataset.label = old;
      button.textContent = ok ? "Copied!" : "Press Ctrl+C";
      button.classList.toggle("snap-done", ok);
      setTimeout(function () { button.textContent = old; button.classList.remove("snap-done"); }, 1600);
    }
    function fallback() {
      var t = el("textarea");
      t.value = text;
      t.setAttribute("readonly", "");
      t.style.position = "fixed";
      t.style.opacity = "0";
      document.body.appendChild(t);
      t.select();
      var ok = false;
      try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
      document.body.removeChild(t);
      done(ok);
    }
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(function () { done(true); }, fallback);
    else fallback();
  }
  function download(name, href) {
    var a = el("a");
    a.href = href;
    a.download = name;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
  }

  // ---- a code box: "Copy code" (upper right), the code, "Open Colab" (lower right) ------------------
  function codeBox(summary, getCode) {
    var det = el("details", "snap-code");
    det.appendChild(el("summary", null, summary));
    var box = el("div", "snap-codebox");
    var copy = el("button", "snap-copy", "Copy code");
    copy.type = "button";
    var wrap = el("div", "sourceCode");                // Quarto's code block: the book's code colors
    var pre = el("pre", "sourceCode python");
    var code = el("code", "sourceCode python");
    pre.appendChild(code);
    wrap.appendChild(pre);
    var foot = el("div", "snap-codefoot");
    foot.appendChild(el("span", "snap-codetip", "Copy the code, open an empty Colab notebook, paste it into a cell and run it (Shift+Enter)."));
    var colab = el("a", "snap-colab", "Open Colab ↗");
    colab.href = COLAB;
    colab.target = "_blank";
    colab.rel = "noopener";
    foot.appendChild(colab);
    box.appendChild(copy);
    box.appendChild(wrap);
    box.appendChild(foot);
    det.appendChild(box);
    function render() { if (det.open) code.innerHTML = highlight(getCode()); }
    det.addEventListener("toggle", render);
    copy.addEventListener("click", function () { copyText(getCode(), copy); });
    det.render = render;
    return det;
  }

  // ---- the panels -----------------------------------------------------------------------------------
  var cards = {};
  function buildPanels() {
    var grid = $("snap-grid");
    panels.forEach(function (p, k) {
      var card = el("section", "snap-card");
      card.id = "panel-" + p.id;
      var head = el("div", "snap-cardhead");
      var title = el("h3", "snap-title anchored");
      var unit = el("div", "snap-unit");
      head.appendChild(el("span", "snap-num", String(k + 1)));
      var words = el("div", "snap-words");
      words.appendChild(title);
      words.appendChild(unit);
      head.appendChild(words);
      var tools = el("div", "snap-tools");
      var seg = null;
      if (p.series.length > 1) {                       // compare mode: which series to draw
        seg = el("div", "snap-seg");
        seg.setAttribute("role", "group");
        seg.setAttribute("aria-label", "Series to compare");
        p.series.forEach(function (s, i) {
          var b = el("button", null, s.label);
          b.type = "button";
          b.addEventListener("click", function () { state.show[p.id] = i; update(p.id); });
          seg.appendChild(b);
        });
        tools.appendChild(seg);
      }
      head.appendChild(tools);
      card.appendChild(head);
      var chart = el("div", "snap-chart");
      chart.id = "chart-" + p.id;
      card.appendChild(chart);
      card.appendChild(el("p", "snap-hint", p.hint));
      var code = codeBox("Show the Python code", function () { return core.panelCode(p, state); });
      card.appendChild(code);
      grid.appendChild(card);
      cards[p.id] = { card: card, title: title, unit: unit, chart: chart, seg: seg, code: code };
    });
  }

  function drawPanel(p) {
    var c = cards[p.id], fig = core.figure(p, state);
    c.title.textContent = fig.title;
    c.unit.textContent = fig.unit;
    if (c.seg) {
      c.seg.hidden = state.countries.length === 1;
      Array.prototype.forEach.call(c.seg.children, function (b, i) {
        b.setAttribute("aria-pressed", String((state.show[p.id] || 0) === i));
      });
    }
    c.card.classList.toggle("snap-empty", fig.empty);
    // Plotly's own camera icon saves the chart as shown (the site hides the toolbar on touch screens)
    window.Plotly.newPlot(c.chart, fig.data, fig.layout, {
      responsive: true, displaylogo: false,
      modeBarButtonsToRemove: ["select2d", "lasso2d", "autoScale2d"],
      toImageButtonOptions: { format: "png", scale: 2,
                              filename: "gmd-snapshots_" + state.countries.join("-") + "_" + p.id }
    });
    c.code.render();
  }

  // ---- the latest values and the GMD's projections --------------------------------------------------
  function table() {
    var t = core.table(state), box = $("snap-table");
    box.innerHTML = "";
    var tab = el("table", "snap-latest");
    var head = el("thead"), r1 = el("tr"), r2 = el("tr");
    var several = state.countries.length > 1, span = 1 + t.years.length;
    r1.appendChild(el("th", "snap-tcol", ""));
    if (several) state.countries.forEach(function (iso, k) {
      var th = el("th", "snap-tgroup snap-c" + k);
      th.colSpan = span;
      th.appendChild(el("span", "snap-dot"));
      th.appendChild(document.createTextNode(" " + core.name(iso)));
      r1.appendChild(th);
    });
    r2.appendChild(el("th", "snap-tcol", "Indicator"));
    state.countries.forEach(function () {
      r2.appendChild(el("th", "snap-tnum", "Latest actual"));
      t.years.forEach(function (y) { r2.appendChild(el("th", "snap-tnum", String(y))); });
    });
    if (several) head.appendChild(r1);
    head.appendChild(r2);
    tab.appendChild(head);
    var body = el("tbody");
    t.rows.forEach(function (row) {
      var tr = el("tr");
      var th = el("th", "snap-tcol");
      var a = el("a", null, row.label);
      a.href = "#panel-" + row.id;
      a.addEventListener("click", function (e) {      // scroll to the chart, keep the view's URL
        e.preventDefault();
        cards[row.id].card.scrollIntoView({ behavior: "smooth", block: "start" });
      });
      th.appendChild(a);
      th.appendChild(el("span", "snap-tunit", " " + row.unit));
      tr.appendChild(th);
      row.cells.forEach(function (cells) {
        cells.forEach(function (c, k) {
          var td = el("td", "snap-tnum" + (c.proj ? " snap-proj" : ""), c.text);
          if (k === 0 && c.year) td.appendChild(el("span", "snap-tyear", " (" + c.year + ")"));
          if (c.proj) td.title = "GMD projection";
          tr.appendChild(td);
        });
      });
      body.appendChild(tr);
    });
    tab.appendChild(body);
    var wrap = el("div", "snap-tablewrap");
    wrap.appendChild(tab);
    box.appendChild(wrap);
    box.appendChild(el("p", "snap-small", t.years.length
      ? "Italic numbers are GMD projections (release " + db.release.name + "). \"Latest actual\" is the last year of actual data."
      : "\"Latest actual\" is the last year of actual data. Turn the GMD projections on to see the forecasts."));
  }

  // ---- the controls ---------------------------------------------------------------------------------
  function heading() {
    var h = $("snap-heading");
    h.innerHTML = "";
    if (state.countries.length === 1) {
      var c = core.info[state.countries[0]];
      h.appendChild(document.createTextNode(c.name));
      var bits = [];
      if (c.pop) bits.push("Population = " + core.fmt(c.pop, c.pop < 1 ? 2 : 1) + "m in " + c.popyear);
      if (c.last < db.release.year - 1) bits.push("data to " + c.last);
      if (bits.length) h.appendChild(el("span", "snap-pop", " (" + bits.join("; ") + ")"));
    } else {
      h.appendChild(document.createTextNode(state.countries.map(function (c) { return core.name(c); }).join(" · ")));
    }
    var ref = core.reference(state);
    $("snap-benchnote").textContent = (ref ? "Gray line: " + core.name(ref) + " (the benchmark; none on the exchange rate)."
      : state.bench === "NONE" ? "No reference line." : core.name(state.bench) + " is shown, so there is no reference line.") +
      (state.proj ? " Dotted lines and the light gray band: the GMD's projections." : "");
  }
  function chips() {
    var box = $("snap-chips");
    box.innerHTML = "";
    state.countries.forEach(function (iso, k) {
      var chip = el("span", "snap-chip snap-c" + k);         // the line color of the country (app.css)
      chip.appendChild(el("span", "snap-dot"));
      chip.appendChild(document.createTextNode(core.name(iso)));
      if (state.countries.length > 1) {
        var x = el("button", "snap-x", "×");
        x.type = "button";
        x.setAttribute("aria-label", "Remove " + core.name(iso));
        x.addEventListener("click", function () {
          state.countries = state.countries.filter(function (c) { return c !== iso; });
          update();
        });
        chip.appendChild(x);
      }
      box.appendChild(chip);
    });
    var left = GmdCore.MAX_COUNTRIES - state.countries.length;
    $("snap-limit").textContent = left > 0 ? "Compare up to " + GmdCore.MAX_COUNTRIES + " countries (" + left + " more)."
                                           : "Five shown: remove one to add another.";
  }
  function years() {
    var a = $("snap-y0"), b = $("snap-y1");
    a.value = state.start;
    b.value = state.end;
    $("snap-n0").value = state.start;
    $("snap-n1").value = state.end;
    $("snap-auto").hidden = state.auto;
    var span = db.last - db.first;
    $("snap-yfill").style.left = (100 * (state.start - db.first) / span) + "%";
    $("snap-yfill").style.right = (100 * (db.last - state.end) / span) + "%";
  }

  var pending = null, scrollWhenDrawn = false;
  function update(only) {
    core.fit(state);                                   // automatic years follow the countries shown
    if (window.history && history.replaceState) history.replaceState(null, "", "#" + core.format(state));
    heading();
    chips();
    years();
    table();
    $("snap-bench").value = state.bench;
    $("snap-proj").checked = state.proj;
    $("snap-whole").render();
    if (only) { drawPanel(core.byId[only]); return; }
    // draw the charts one per frame (the page stays responsive)
    if (pending) cancelAnimationFrame(pending);
    var todo = panels.slice();
    (function next() {
      var p = todo.shift();
      if (!p) {
        pending = null;
        if (scrollWhenDrawn) { scrollWhenDrawn = false; afterLoad(); }
        return;
      }
      drawPanel(p);
      pending = requestAnimationFrame(next);
    })();
  }

  function show(iso) { state.countries = [iso]; state.focus = null; update(); }
  function add(iso) {
    if (state.countries.indexOf(iso) >= 0) return;
    if (state.countries.length >= GmdCore.MAX_COUNTRIES) { flash($("snap-limit")); return; }
    state.countries = state.countries.concat([iso]);
    update();
  }
  function flash(e) { e.classList.remove("snap-flash"); void e.offsetWidth; e.classList.add("snap-flash"); }

  // the type-ahead search: Enter or a click shows the country, "+ Compare" (or Shift+Enter) adds it
  function search() {
    var input = $("snap-search"), list = $("snap-suggest"), hits = [], active = 0;
    function norm(s) { return s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase(); }
    var all = db.countries.map(function (c) {
      var other = (db.aliases[c.iso3] || "").split(", ").filter(Boolean).concat([c.iso3]).map(norm);
      return { iso3: c.iso3, name: c.name, last: c.last, lname: norm(c.name), other: other,
               key: norm(c.name + " " + c.iso3 + " " + (db.aliases[c.iso3] || "")) };
    }).sort(function (a, b) { return a.name.localeCompare(b.name); });
    // the best matches first: the name, then an alias or the code, the start of the name, the start of a
    // word, anywhere (so "korea" finds South Korea, whose alias is "Korea", before North Korea)
    function rank(c, t) {
      if (c.lname === t) return 0;
      if (c.other.indexOf(t) >= 0) return 1;
      if (c.lname.indexOf(t) === 0) return 2;
      if ((" " + c.key).indexOf(" " + t) >= 0) return 3;
      return 4;
    }
    function render() {
      list.innerHTML = "";
      list.hidden = !hits.length;
      input.setAttribute("aria-expanded", String(!!hits.length));
      hits.forEach(function (h, i) {
        var li = el("li", i === active ? "snap-active" : null);
        li.setAttribute("role", "option");
        li.id = "snap-opt-" + i;
        var go = el("button", "snap-go");
        go.type = "button";
        go.innerHTML = esc(h.name) + ' <span class="snap-iso">' + h.iso3 +
          (h.last < db.release.year - 1 ? " · to " + h.last : "") + "</span>";
        go.addEventListener("mousedown", function (e) { e.preventDefault(); pick(h, false); });
        var plus = el("button", "snap-plus", "+ Compare");
        plus.type = "button";
        plus.title = "Add " + h.name + " to the charts";
        plus.addEventListener("mousedown", function (e) { e.preventDefault(); pick(h, true); });
        li.appendChild(go);
        li.appendChild(plus);
        list.appendChild(li);
      });
      if (hits.length) input.setAttribute("aria-activedescendant", "snap-opt-" + active);
    }
    function pick(h, compare) {
      input.value = "";
      hits = [];
      render();
      if (compare) add(h.iso3); else show(h.iso3);
    }
    input.addEventListener("input", function () {
      var t = norm(input.value.trim());
      active = 0;
      hits = !t ? [] : all.filter(function (c) { return c.key.indexOf(t) >= 0; }).sort(function (a, b) {
        return rank(a, t) - rank(b, t);
      }).slice(0, 8);
      render();
    });
    input.addEventListener("keydown", function (e) {
      if (!hits.length) return;
      if (e.key === "ArrowDown") { active = (active + 1) % hits.length; render(); e.preventDefault(); }
      else if (e.key === "ArrowUp") { active = (active + hits.length - 1) % hits.length; render(); e.preventDefault(); }
      else if (e.key === "Enter") { pick(hits[active], e.shiftKey); e.preventDefault(); }
      else if (e.key === "Escape") { hits = []; render(); }
    });
    input.addEventListener("blur", function () { setTimeout(function () { hits = []; render(); }, 150); });
  }

  function controls() {
    var countries = db.countries.slice().sort(function (a, b) { return a.name.localeCompare(b.name); });
    // the benchmark menu: the US, no line, then any country
    var sel = $("snap-bench");
    [["USA", "United States"], ["NONE", "None (no reference line)"]].forEach(function (o) {
      var opt = el("option", null, o[1]);
      opt.value = o[0];
      sel.appendChild(opt);
    });
    [["Any country", countries]].forEach(function (g) {
      var og = el("optgroup");
      og.label = g[0];
      g[1].forEach(function (c) {
        if (c.iso3 === "USA") return;
        var opt = el("option", null, c.name);
        opt.value = c.iso3;
        og.appendChild(opt);
      });
      sel.appendChild(og);
    });
    sel.addEventListener("change", function () { state.bench = sel.value; update(); });
    $("snap-proj").addEventListener("change", function () { state.proj = $("snap-proj").checked; update(); });
    $("snap-auto").addEventListener("click", function () { state.auto = true; update(); });

    // the years: two range inputs on one track
    ["snap-y0", "snap-y1"].forEach(function (id, k) {
      var r = $(id);
      r.min = db.first;
      r.max = db.last;
      r.step = 1;
      r.addEventListener("input", function () {
        var a = +$("snap-y0").value, b = +$("snap-y1").value;
        if (b - a < 5) { if (k === 0) a = b - 5; else b = a + 5; }
        state.start = Math.max(db.first, a);
        state.end = Math.min(db.last, b);
        if (state.end - state.start < 5) { state.start = state.end - 5; }
        state.auto = false;
        years();
      });
      r.addEventListener("change", function () { update(); });
    });
    // the same years typed in two boxes (the slider spans centuries)
    ["snap-n0", "snap-n1"].forEach(function (id, k) {
      var n = $(id);
      n.min = db.first;
      n.max = db.last;
      n.addEventListener("change", function () {
        var a = parseInt($("snap-n0").value, 10), b = parseInt($("snap-n1").value, 10);
        if (isNaN(a) || isNaN(b)) { years(); return; }
        a = Math.max(db.first, Math.min(a, db.last - 5));
        b = Math.min(db.last, Math.max(b, db.first + 5));
        if (b - a < 5) { if (k === 0) b = a + 5; else a = b - 5; }
        state.start = a;
        state.end = b;
        state.auto = false;
        update();
      });
    });

    $("snap-csv").addEventListener("click", function () {
      var url = URL.createObjectURL(new Blob([core.csv(state)], { type: "text/csv" }));
      download("gmd-snapshots_" + state.countries.join("-") + "_" + state.start + "-" + state.end + ".csv", url);
      setTimeout(function () { URL.revokeObjectURL(url); }, 4000);
    });
    $("snap-share").addEventListener("click", function () {
      copyText(location.href.split("#")[0] + "#" + core.format(state), $("snap-share"));
    });
    $("snap-reset").addEventListener("click", function () {
      state = core.defaults(state.countries[0]);
      update();
    });

    // the quick links and the index of all countries
    function link(c) {
      var a = el("a", null, c.name);
      a.href = "#c=" + c.iso3;
      a.dataset.iso = c.iso3;
      return a;
    }
    var byIso = {};
    db.countries.forEach(function (c) { byIso[c.iso3] = c; });
    var quick = $("snap-quick");
    JSON.parse(document.getElementById("snap-quicklinks").textContent).forEach(function (row, k) {
      if (k) quick.appendChild(el("span", "snap-sep", "/"));
      row.forEach(function (iso) {
        if (iso && iso.c) {                          // a comparison: {label, c: [iso3, ...]}
          var cmp = el("a", "snap-qlink", iso.label);
          cmp.href = "#c=" + iso.c.join(",");
          cmp.title = iso.c.map(function (x) { return byIso[x] ? byIso[x].name : x; }).join(", ");
          quick.appendChild(cmp);
          return;
        }
        if (!byIso[iso]) return;
        var a = link({ iso3: iso, name: iso });
        a.title = byIso[iso].name;
        a.className = "snap-qlink";
        quick.appendChild(a);
      });
    });
    var grid = $("snap-index-grid");
    countries.forEach(function (c) {
      var li = el("li");
      li.appendChild(link(c));
      if (c.last < db.release.year - 1) li.appendChild(el("span", "snap-iso", " to " + c.last));
      grid.appendChild(li);
    });
    // links to a state (#c=...): the quick links, the index, the Explore questions
    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest("a[href^='#c=']");
      if (!a) return;
      e.preventDefault();
      e.stopPropagation();
      state = core.parse(a.getAttribute("href"), state.countries[0]);
      update();
      var idx = $("snap-index");
      if (idx && idx.contains(a)) idx.open = false;
      scrollToSnapshot();
    }, true);
    window.addEventListener("hashchange", function () {
      var h = location.hash.replace(/^#/, "");
      if (!h || h === core.format(state)) return;
      state = core.parse(h, state.countries[0]);
      update();
    });
  }
  // after the page's load event (the browser and Quarto set the scroll position until then), and once more
  // when late layout (fonts, the table of contents) has settled
  function afterLoad() {
    function go() { scrollToSnapshot("auto"); setTimeout(function () { scrollToSnapshot("auto"); }, 300); }
    if (document.readyState === "complete") go(); else window.addEventListener("load", go, { once: true });
  }
  function scrollToSnapshot(behavior) {
    var top = state.focus ? cards[state.focus].card : $("snap-heading");
    top.scrollIntoView({ behavior: behavior || "smooth", block: "start" });
  }

  // ---- start ----------------------------------------------------------------------------------------
  function start(data) {
    db = data;
    core = new GmdCore.Gmd(db, panels, { benchmark: root.dataset.benchmark || "USA" });
    state = core.parse(location.hash, root.dataset.default || "USA");
    var whole = codeBox("Show the Python code for the whole snapshot", function () { return core.snapshotCode(state); });
    whole.id = "snap-whole";
    $("snap-wholebox").appendChild(whole);
    buildPanels();
    controls();
    search();
    root.classList.remove("snap-loading");
    $("snap-status").textContent = "";
    // a link to a view (from a chapter or a shared link) opens on its snapshot, once every chart is drawn
    scrollWhenDrawn = state.focus || /^#c=/.test(location.hash);
    update();
  }
  fetch(root.dataset.src).then(function (r) {
    if (!r.ok) throw new Error("HTTP " + r.status);
    return r.json();
  }).then(start).catch(function (e) {
    $("snap-status").textContent = "The data could not be loaded (" + e.message + "). Reload the page to try again.";
  });
})();
