/* views-quality.js: Quality of Speculation / 思辨的品质, what a future is judged by. Data: glossary.json → qualities (the 17
   in methodtree.py plus the ones in quality.py), matrix, and quality {families, criteria, tensions} (data/src/quality.py).
   Parts: the qualities grouped by family (dials, from views-methods.js), the criteria each tradition uses, the tensions
   between qualities, and the methods × qualities matrix. #/qualities is the same page. */
(() => {
  "use strict";
  const F = window.FRI;
  const { esc } = F;

  const tup = (x) => (Array.isArray(x) ? { id: x[0], en: x[1], zh: x[2], desc_en: x[3], desc_zh: x[4] } : x);
  const qChip = (q) => (q ? `<a class="chip chip--q" href="${F.withQ("#/quality", { q: q.id })}">${esc(F.nm(q))}</a>` : "");
  const cites = (x) => ((x.cite || []).length || (x.sources || []).length ? `<details class="morder__src"><summary class="mono">${esc(F.S().sources)} ${(x.cite || []).length + (x.sources || []).length}</summary>${(x.sources || []).map((id) => F.workById[id]).filter(Boolean).map(F.workLine).join("")}${(x.cite || []).map((c) => `<p class="dial__cite">${esc(c)}</p>`).join("")}</details>` : "");

  function criteriaCard(c, G) {
    return `<article class="qcrit" id="c-${esc(c.id)}">
      <header><h3 class="qcrit__h">${esc(F.nm(c))}${F.nm2(c) ? ` <small>${esc(F.nm2(c))}</small>` : ""}</h3>
        <p class="qcrit__by mono">${esc([c.by, c.year].filter(Boolean).join(" · "))}${F.L(c, "tradition") ? ` · ${esc(F.L(c, "tradition"))}` : ""}</p></header>
      ${F.L(c, "desc") ? `<p>${esc(F.L(c, "desc"))}</p>` : ""}
      <dl class="qcrit__list">${(c.criteria || []).map((it) => `<div><dt>${esc(F.nm(it))}${it.quality && G.quality[it.quality] ? ` <a class="qcrit__q mono" href="${F.withQ("#/quality", { q: it.quality })}">→ ${esc(F.nm(G.quality[it.quality]))}</a>` : ""}</dt><dd>${esc(F.L(it, "def"))}</dd></div>`).join("")}</dl>
      ${c.url ? `<p class="mono"><a href="${esc(c.url)}" rel="noopener" target="_blank">${esc(F.S().source_link || "Source")} ↗</a></p>` : ""}
      ${cites(c)}</article>`;
  }

  const tension = (t, G) => `<li class="qten"><p class="qten__pair">${qChip(G.quality[t.a])}<span class="qten__x mono" aria-hidden="true">⇄</span>${qChip(G.quality[t.b])}</p>
    <h3 class="qten__h">${esc(F.nm(t))}</h3><p>${esc(F.L(t, "note"))}</p>${cites(t)}</li>`;

  F.views.quality = (r) => {
    const S = F.S(), G = F.G;
    const head = F.head(esc(S.quality_title), esc(S.quality_lede));
    if (!G) return { title: S.nav_quality, nav: "quality", html: head + F.loading() };
    if (!G.qualities.length) return { title: S.nav_quality, nav: "quality", html: head + F.writing(S.nav_quality) };
    const qsel = (G.qualities.find((q) => q.id === r.q.get("q")) || {}).id || "";
    const QD = G.qdata || {};
    const fams = (QD.families || []).map(tup), crit = QD.criteria || [], tens = QD.tensions || [];
    const placed = new Set(fams.flatMap((f) => f.qualities || []));
    const rest = G.qualities.filter((q) => !placed.has(q.id));
    let no = 0;
    const famHtml = fams.length
      ? fams.map((f) => { const qs = (f.qualities || []).map((id) => G.qualities.find((q) => q.id === id)).filter(Boolean);
          return qs.length ? `<section class="qfam" id="f-${esc(f.id)}"><h3 class="qfam__h">${esc(F.nm(f))}${F.nm2(f) ? ` <small>${esc(F.nm2(f))}</small>` : ""}<small class="mono">${qs.length}</small></h3>
            ${F.L(f, "desc") ? `<p class="qfam__d">${esc(F.L(f, "desc"))}</p>` : ""}${F.L(f, "ask") ? `<p class="dial__ask">${esc(F.L(f, "ask"))}</p>` : ""}
            <div class="dials">${qs.map((q) => F.qualityDial(q, ++no)).join("")}</div></section>` : ""; }).join("") +
        (rest.length ? `<section class="qfam"><div class="dials">${rest.map((q) => F.qualityDial(q, ++no)).join("")}</div></section>` : "")
      : `<div class="dials">${G.qualities.map((q) => F.qualityDial(q, ++no)).join("")}</div>`;
    const toc = `<nav class="mtoc mono" aria-label="${esc(S.mf_parts)}"><a href="#/quality" data-jump="q-families">${esc(S.q_families)}</a>${crit.length ? `<a href="#/quality" data-jump="q-criteria">${esc(S.q_criteria)}</a>` : ""}${tens.length ? `<a href="#/quality" data-jump="q-tensions">${esc(S.q_tensions)}</a>` : ""}<a href="#/quality" data-jump="matrix">${esc(S.matrix)}</a></nav>`;
    const fchips = fams.length ? `<div class="chips lanechips">${fams.map((f) => `<a class="chip" href="#/quality" data-jump="f-${esc(f.id)}">${esc(F.nm(f))}<small>${(f.qualities || []).length}</small></a>`).join("")}</div>` : "";
    return {
      title: S.quality_title, nav: "quality", keepScroll: !!qsel,
      html: head + `<p class="count mono">${esc(S.q_count(G.qualities.length, fams.length, crit.length, tens.length))}</p>` + toc +
        F.section(esc(S.q_families), `<p class="sec__lede">${esc(S.q_families_lede)}</p>` + fchips + famHtml, { n: G.qualities.length, id: "q-families" }) +
        (crit.length ? F.section(esc(S.q_criteria), `<p class="sec__lede">${esc(S.q_criteria_lede)}</p><div class="qcrits">${crit.map((c) => criteriaCard(c, G)).join("")}</div>`, { n: crit.length, id: "q-criteria" }) : "") +
        (tens.length ? F.section(esc(S.q_tensions), `<p class="sec__lede">${esc(S.q_tensions_lede)}</p><ul class="qtens">${tens.map((t) => tension(t, G)).join("")}</ul>`, { n: tens.length, id: "q-tensions" }) : "") +
        F.qualityMatrix(qsel),
      after: () => { if (qsel && !r.same) { const el = F.$("#matrix .colsel") || F.$("#q-" + CSS.escape(qsel)); if (el) el.scrollIntoView({ block: "center" }); } },
    };
  };
  F.views.qualities = F.views.quality;
})();
