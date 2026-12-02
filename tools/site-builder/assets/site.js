/* Recycling Empire — site behaviour: tooltip bubble, wide-table column pinning,
   search overlay, sources filter, TOC scroll-spy.
   No dependencies; every page works without this file. */
(function () {
  "use strict";
  var rootMeta = document.querySelector('meta[name="doc-root"]');
  var ROOT = rootMeta ? rootMeta.getAttribute("content") : "./";

  /* ---------- hover/focus tooltips ----------
     One dark bubble for the whole page, positioned by JS and clamped to the
     viewport (CSS pseudo-element tooltips cannot be clamped, and sentence-
     sized highlight spans sit anywhere in the line). Replaces the native
     title attribute to avoid double tooltips. */
  var tip = document.createElement("div");
  tip.className = "tipbubble";
  tip.setAttribute("role", "tooltip");
  document.body.appendChild(tip);
  var tipEl = null;

  function tipShow(el) {
    tipEl = el;
    tip.textContent = el.getAttribute("data-tip") || "";
    tip.classList.add("on");
    tip.classList.remove("above");
    tip.style.left = "0px";
    tip.style.top = "0px";
    var r = el.getBoundingClientRect();
    var tw = tip.offsetWidth, th = tip.offsetHeight;
    var cx = r.left + Math.min(r.width / 2, tw / 2 + 10);
    var x = Math.max(8, Math.min(cx - tw / 2, window.innerWidth - tw - 8));
    var y = r.bottom + 9;                        /* default: BELOW the target */
    if (y + th > window.innerHeight - 8) {       /* no room below -> flip above */
      y = Math.max(46, r.top - th - 9);
      tip.classList.add("above");
    }
    tip.style.left = x + "px";
    tip.style.top = y + "px";
    tip.style.setProperty("--arrowx", Math.max(10, Math.min(cx - x, tw - 10)) + "px");
  }
  function tipHide() { tipEl = null; tip.classList.remove("on"); }

  document.addEventListener("mouseover", function (e) {
    var el = e.target && e.target.closest ? e.target.closest("[data-tip]") : null;
    if (el) tipShow(el);
  });
  document.addEventListener("mouseout", function (e) {
    var el = e.target && e.target.closest ? e.target.closest("[data-tip]") : null;
    if (el && (!e.relatedTarget || !el.contains(e.relatedTarget))) tipHide();
  });
  document.addEventListener("focusin", function (e) {
    var el = e.target && e.target.closest ? e.target.closest("[data-tip]") : null;
    if (el) tipShow(el);
  });
  document.addEventListener("focusout", function () { tipHide(); });
  document.addEventListener("touchstart", function (e) {
    var el = e.target && e.target.closest ? e.target.closest("[data-tip]") : null;
    if (el) { tipShow(el); } else { tipHide(); }
  }, { passive: true });
  var tipRaf = 0;
  window.addEventListener("scroll", function () {
    if (!tipEl || tipRaf) return;
    tipRaf = requestAnimationFrame(function () { tipRaf = 0; tipShow(tipEl); });
  }, { passive: true });
  window.addEventListener("resize", tipHide);
  Array.prototype.forEach.call(document.querySelectorAll("[data-tip][title]"), function (el) {
    el.removeAttribute("title");
  });

  /* ---------- the shortcut hint matches the platform ---------- */
  var kbd = document.querySelector("#searchbtn kbd");
  if (kbd && /Mac|iPhone|iPad/.test(navigator.platform || navigator.userAgent || "")) kbd.textContent = "⌘ K";

  /* ---------- footer codes chip: what M-01 / INV-01 / C-14 / P2 mean ---------- */
  var legend = document.querySelector("footer .legend");
  if (legend && !legend.querySelector("a.codes-chip")) {
    var chip = document.createElement("a");
    chip.className = "chip chip-slate codes-chip";
    // the chip must point at the glossary of the material you are IN: with a
    // second material live, the hardcoded path sent every reader to cigarette
    // butts
    var mm = (location.pathname || "").match(/\/materials\/([a-z0-9\-]+)\//);
    if (!mm) return;                       // site-level pages have no codes
    chip.href = ROOT + "materials/" + mm[1] + "/glossary.html#codes-on-this-site";
    chip.setAttribute("data-tip", "M-01..M-08 action plans · INV-01 inventions · C-01..C-22 registry cards · P1..P5 batch-02 proposals · S1-S5 INV-01 output streams · F0-F5 process families · superscript numbers = that page's sources — full table on the Glossary page");
    chip.textContent = "Codes: what M-01, INV-01, C-14, P2 mean";
    legend.appendChild(chip);
  }

  /* ---------- R9: on mobile the section nav starts collapsed ---------- */
  var narrow = window.matchMedia && window.matchMedia("(max-width: 860px)");
  function collapseNarrow() {
    if (!narrow || !narrow.matches) return;
    Array.prototype.forEach.call(document.querySelectorAll("details.secdisc"), function (d) {
      if (!d.dataset.userToggled) d.removeAttribute("open");
    });
  }
  collapseNarrow();
  if (narrow && narrow.addEventListener) narrow.addEventListener("change", collapseNarrow);
  Array.prototype.forEach.call(document.querySelectorAll("details.secdisc"), function (d) {
    d.addEventListener("toggle", function () { d.dataset.userToggled = "1"; });
  });

  /* ---------- wide tables: pin the second (identity) column too ----------
     CSS pins column 1; JS measures column 1's real width and pins column 2
     beside it. Skipped on narrow screens where two pinned columns would
     leave no room to scroll. */
  var wideTables = document.querySelectorAll("table.tbl.wide");
  function pinMeasure() {
    Array.prototype.forEach.call(wideTables, function (t) {
      var cell = t.querySelector("tbody tr:first-child > td:first-child") ||
                 t.querySelector("thead tr:first-child > th:first-child");
      if (!cell) return;
      var w = cell.offsetWidth;
      if (w > 0) t.style.setProperty("--pinw", w + "px");
      t.classList.toggle("pin2", window.innerWidth >= 700);
    });
  }
  if (wideTables.length) {
    pinMeasure();
    var pinTimer;
    window.addEventListener("resize", function () {
      clearTimeout(pinTimer);
      pinTimer = setTimeout(pinMeasure, 150);
    });
    window.addEventListener("load", pinMeasure);
  }

  /* ---------- search overlay ---------- */
  var overlay = document.getElementById("soverlay");
  var btn = document.getElementById("searchbtn");
  var input = document.getElementById("sinput");
  var results = document.getElementById("sresults");
  var INDEX = null;
  var sel = -1;
  var current = [];

  /* R7 step 1: reader vocabulary the corpus writes differently. Each query
     term also scores its synonyms (discounted); short terms (<=3 chars, e.g.
     "cd", "ca") match on word boundaries so they don't hit every word. */
  var SYNONYMS = {
    "cd": ["cadmium"], "cadmium": ["cd"],
    "ca": ["cellulose acetate"],
    "zwb": ["zero waste box"], "zero waste box": ["zwb"],
    "butt": ["cigarette filter"], "butts": ["cigarette filters"],
    "cigarette filter": ["butt"], "cigarette filters": ["butts"]
  };
  function rxTerm(term) { return term.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }
  function containsTerm(hay, term) {
    if (!hay) return false;
    if (term.length <= 3) return new RegExp("(^|[^a-z0-9])" + rxTerm(term) + "([^a-z0-9]|$)").test(hay);
    return hay.indexOf(term) !== -1;
  }
  /* R7: reader-style queries carry noise words ("how do I recycle butts")
     that would otherwise match shelf-record titles; they are skipped unless
     the query is made of nothing else. */
  var STOP = { "how":1,"do":1,"does":1,"did":1,"i":1,"what":1,"when":1,"where":1,"why":1,"is":1,
               "are":1,"was":1,"were":1,"the":1,"a":1,"an":1,"to":1,"of":1,"in":1,"on":1,"for":1,
               "and":1,"or":1,"can":1,"could":1,"should":1,"would":1,"my":1,"me":1,"you":1,"it":1,
               "this":1,"that":1,"with":1 };
  function queryTerms(q) {
    var all = q.toLowerCase().split(/\s+/).filter(Boolean);
    var kept = all.filter(function (t) { return !STOP[t]; });
    return kept.length ? kept : all;
  }

  function loadIndex() {
    if (INDEX) return Promise.resolve(INDEX);
    return fetch(ROOT + "assets/search-index.json")
      .then(function (r) { return r.json(); })
      .then(function (j) { INDEX = j; return j; })
      .catch(function () { INDEX = []; return INDEX; });
  }

  function score(entry, q) {
    var t = (entry.t || "").toLowerCase(), s = (entry.s || "").toLowerCase(), x = (entry.x || "").toLowerCase();
    var sc = 0;
    if (t === q) sc += 60;
    if (containsTerm(t, q)) { if (t.indexOf(q) === 0) sc += 40; else sc += 24; }
    if (containsTerm(s, q)) sc += 8;
    if (containsTerm(x, q)) sc += 6;
    return sc;
  }

  function search(q) {
    if (!q) { results.innerHTML = ""; return; }
    var terms = queryTerms(q);
    var hits = [];
    for (var i = 0; i < INDEX.length; i++) {
      var total = 0;
      for (var j = 0; j < terms.length; j++) {
        total += score(INDEX[i], terms[j]);
        var syn = SYNONYMS[terms[j]];
        if (syn) {
          for (var n = 0; n < syn.length; n++) total += 0.7 * score(INDEX[i], syn[n]);
        }
      }
      if (total > 0) {
        /* R7 step 1: explanation pages outrank shelf/source records */
        if (INDEX[i].k === "source") total *= 0.55;
        else if (INDEX[i].k === "data") total *= 0.8;
        hits.push({ e: INDEX[i], sc: total });
      }
    }
    hits.sort(function (a, b) { return b.sc - a.sc; });
    /* R7 step 2: section entries share their page's title — keep the best
       hit per page so one page cannot flood the list */
    var seen = {}, top = [];
    for (var k = 0; k < hits.length && top.length < 10; k++) {
      var base = hits[k].e.u.split("#")[0];
      if (seen[base]) continue;
      seen[base] = 1;
      top.push(hits[k]);
    }
    current = top;
    sel = -1;
    results.innerHTML = current.map(function (h, k) {
      var url = ROOT + h.e.u.replace(/^\.\//, "");
      return '<a href="' + url + '" data-i="' + k + '">' +
        '<div class="st">' + escapeHtml(h.e.t) + '</div>' +
        (h.e.s ? '<div class="ss">' + escapeHtml(h.e.s) + '</div>' : '') +
        '<div class="sx">' + escapeHtml((h.e.x || "").slice(0, 180)) + ((h.e.x || "").length > 180 ? '…' : '') + '</div></a>';
    }).join("") || '<p class="shint">No results.</p>';
  }

  function escapeHtml(s) {
    return s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }

  function openOverlay() {
    overlay.hidden = false;
    loadIndex().then(function () { input.focus(); });
  }
  function closeOverlay() {
    if (!overlay || overlay.hidden) return;
    overlay.hidden = true;
    if (btn) btn.focus();          /* keyboard users keep their place */
  }

  if (btn) btn.addEventListener("click", openOverlay);
  if (overlay) overlay.addEventListener("click", function (e) { if (e.target === overlay) closeOverlay(); });
  document.addEventListener("keydown", function (e) {
    if ((e.ctrlKey || e.metaKey) && (e.key === "k" || e.key === "K")) { e.preventDefault(); openOverlay(); }
    if (e.key === "/" && overlay.hidden && document.activeElement.tagName !== "INPUT"
        && document.activeElement.tagName !== "TEXTAREA") { openOverlay(); }
    if (e.key === "Escape") closeOverlay();
    if ((e.key === "ArrowDown" || e.key === "ArrowUp") && current.length) {
      e.preventDefault();
      sel = e.key === "ArrowDown" ? Math.min(sel + 1, current.length - 1) : Math.max(sel - 1, 0);
      var links = results.querySelectorAll("a");
      for (var i = 0; i < links.length; i++) links[i].classList.toggle("sel", i === sel);
    }
    if (e.key === "Enter" && !overlay.hidden && current.length) {
      var go = sel >= 0 ? current[sel] : current[0];
      if (go) { e.preventDefault(); window.location.href = ROOT + go.e.u.replace(/^\.\//, ""); }
    }
  });
  if (input) input.addEventListener("input", function () { loadIndex().then(function () { search(input.value.trim()); }); });

  /* ---------- sources filter ---------- */
  var filter = document.getElementById("srcfilter");
  var table = document.getElementById("srctable");
  if (filter && table) {
    filter.addEventListener("input", function () {
      var q = filter.value.toLowerCase();
      var rows = table.querySelectorAll("tbody tr");
      for (var i = 0; i < rows.length; i++) {
        rows[i].style.display = rows[i].textContent.toLowerCase().indexOf(q) !== -1 ? "" : "none";
      }
    });
  }

  /* ---------- TOC scroll-spy ---------- */
  var toc = document.querySelector(".toc");
  if (toc) {
    var links = toc.querySelectorAll("a[href^='#']");
    var heads = [];
    for (var i = 0; i < links.length; i++) {
      var id = links[i].getAttribute("href").slice(1);
      var el = document.getElementById(id);
      if (el) heads.push({ a: links[i], el: el });
    }
    if (heads.length && "IntersectionObserver" in window) {
      var active = null;
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) {
            if (active) active.a.classList.remove("active");
            for (var i = 0; i < heads.length; i++) {
              if (heads[i].el === en.target) { active = heads[i]; heads[i].a.classList.add("active"); break; }
            }
          }
        });
      }, { rootMargin: "0px 0px -70% 0px" });
      heads.forEach(function (h) { io.observe(h.el); });
    }
  }
})();
