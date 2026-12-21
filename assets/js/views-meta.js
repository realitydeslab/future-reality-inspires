/* views-meta.js: Meta Future / 元未来, how futures are generated. Data: glossary.json → metafuture {groups, dimensions, verbs,
   levels, orders} (data/src/metafuture*.py). Four parts: the orders of futures (predicting the prediction), the ladder of
   anticipation (who or what runs ahead of the present), the lexicon of future-acts (#/verb/<id> opens one verb's anatomy),
   and the anatomy table (verbs × dimensions). */
(() => {
  "use strict";
  const F = window.FRI;
  const { esc } = F;

  const HUES = [210, 25, 285, 140, 45, 330, 180, 95, 255];
  let MG = null, MGsrc = null;
  const index = () => {
    const g = F.G && F.G.metafuture;
    if (!g) return null;
    if (MGsrc === g) return MG;
    const by = (a) => Object.fromEntries((a || []).map((x) => [x.id, x]));
    const tup = (x) => (Array.isArray(x) ? { id: x[0], en: x[1], zh: x[2], desc_en: x[3], desc_zh: x[4] } : x);
    const G = { groups: (g.groups || []).map(tup), verbs: g.verbs || [], levels: [...(g.levels || [])].sort((a, b) => a.order - b.order),
      orders: [...(g.orders || [])].sort((a, b) => a.order - b.order) };
    G.dims = (g.dimensions || []).map((d) => ({ ...tup(d), values: (d.values || []).map(tup) }));
    G.group = by(G.groups); G.verb = by(G.verbs); G.dim = by(G.dims);
    G.val = {}; G.dims.forEach((d) => { G.val[d.id] = by(d.values); });
    G.hue = (gid) => { const i = G.groups.findIndex((x) => x.id === gid); return HUES[(i < 0 ? 0 : i) % HUES.length]; };
    G.inGroup = {}; G.verbs.forEach((v) => (G.inGroup[v.group] = G.inGroup[v.group] || []).push(v));
    MG = G; MGsrc = g;
    return G;
  };
  F.metaGraph = index;

  const concepts = (ids) => (ids || []).map((id) => F.G.concept[id]).filter(Boolean);
  const verbChip = (v, G) => (v ? `<a class="chip chip--verb" href="#/verb/${esc(v.id)}" style="--lh:${G.hue(v.group)}">${esc(F.nm(v))}</a>` : "");
  const row = (lab, body) => (body ? `<div class="term__rel"><span class="term__lab mono">${esc(lab)}</span><span class="chips">${body}</span></div>` : "");
  const pair = (lab, x, k) => (F.L(x, k) ? `<p class="term__note"><span class="term__lab mono">${esc(lab)}</span> ${esc(F.L(x, k))}</p>` : "");
  const cites = (x) => ((x.cite || []).length ? `<div class="dial__src"><span class="term__lab mono">${esc(F.S().sources)}</span>${x.cite.map((c) => `<p class="dial__cite">${esc(c)}</p>`).join("")}</div>` : "");
  const works = (x) => { const w = (x.sources || []).map((id) => F.workById[id]).filter(Boolean); return w.length ? `<div class="mpanel__works">${w.map(F.workLine).join("")}</div>` : ""; };
  const valIndex = (G, d, vid) => G.dims.find((x) => x.id === d).values.findIndex((v) => v.id === vid);

  /* ---------- one verb ---------- */
  function panel(v, G) {
    const S = F.S(), gr = G.group[v.group];
    const dims = G.dims.filter((d) => v.dims && v.dims[d.id]).map((d) => {
      const vals = [].concat(v.dims[d.id]).map((id) => G.val[d.id][id]).filter(Boolean);
      return `<div><dt title="${esc(F.L(d, "desc"))}">${esc(F.nm(d))}</dt><dd>${vals.map((x) => `<span class="vval" style="--vi:${valIndex(G, d.id, x.id)}">${esc(F.nm(x))}</span>`).join(" ")}</dd></div>`;
    }).join("");
    return `<article class="mpanel vpanel" style="--lh:${G.hue(v.group)}" aria-labelledby="mp-title">
      <a class="mpanel__close mono" href="#/meta" aria-label="${esc(S.close)}">✕</a>
      <p class="mpanel__lane mono"><span class="lane-dot"></span>${esc(gr ? F.nm(gr) : "")}</p>
      <h1 class="mpanel__title" id="mp-title" tabindex="-1">${esc(F.nm(v))}</h1>${F.nm2(v) ? `<p class="fhead__alt">${esc(F.nm2(v))}</p>` : ""}
      ${v.zh_words ? `<p class="mpanel__when">${esc(v.zh_words)}</p>` : ""}
      ${v.by ? `<p class="mpanel__by">${esc(v.by)}</p>` : ""}
      <p class="mpanel__desc">${esc(F.L(v, "def"))}</p>
      ${pair(S.mf_ety, v, "ety")}
      ${dims ? `<dl class="vdims">${dims}</dl>` : ""}
      ${row(S.not_confuse, (v.vs || []).map((id) => verbChip(G.verb[id], G)).join(""))}
      ${pair(S.mf_diff, v, "vs_note")}
      ${pair(S.mf_example, v, "example")}
      ${pair(S.mf_fails, v, "fails")}
      ${row(S.terms, concepts(v.concepts).map((c) => F.conceptChip(c)).join(""))}
      ${works(v)}${cites(v)}
    </article>`;
  }

  const ex = (o) => { const e = F.L(o, "examples"); const a = Array.isArray(e) ? e : e ? [e] : []; return a.length ? `<ul class="mrung__ex">${a.map((x) => `<li>${esc(x)}</li>`).join("")}</ul>` : ""; };
  /* ---------- the orders: predicting the prediction ---------- */
  const orders = (G) => `<ol class="morders">${G.orders.map((o) => `<li class="morder" style="--o:${o.order}">
      <span class="morder__n mono">${esc(String(o.order))}</span><h3 class="morder__h">${esc(F.nm(o))}${F.nm2(o) ? ` <small>${esc(F.nm2(o))}</small>` : ""}</h3>
      <p>${esc(F.L(o, "def"))}</p>${ex(o)}
      ${concepts(o.concepts).length ? `<div class="chips">${concepts(o.concepts).map((c) => F.conceptChip(c)).join("")}</div>` : ""}
      ${(o.cite || []).length ? `<details class="morder__src"><summary class="mono">${esc(F.S().sources)} ${o.cite.length}</summary>${o.cite.map((c) => `<p class="dial__cite">${esc(c)}</p>`).join("")}</details>` : ""}</li>`).join("")}</ol>`;

  /* ---------- the ladder of anticipation, top rung first ---------- */
  const ladder = (G) => `<ol class="mladder" reversed>${[...G.levels].reverse().map((l) => `<li class="mrung" id="lv-${esc(l.id)}">
      <div class="mrung__h"><span class="mrung__n mono">${esc(String(l.order))}</span><h3>${esc(F.nm(l))}${F.nm2(l) ? ` <small>${esc(F.nm2(l))}</small>` : ""}</h3></div>
      <p>${esc(F.L(l, "def"))}</p>
      ${(l.examples || []).length ? `<ul class="mrung__ex">${l.examples.map((e) => `<li>${esc(F.nm(e))}</li>`).join("")}</ul>` : ""}
      ${F.L(l, "meta") ? `<p class="mrung__meta"><span class="term__lab mono">${esc(F.S().mf_meta_here)}</span> ${esc(F.L(l, "meta"))}</p>` : ""}
      ${l.by ? `<p class="mpanel__by">${esc(l.by)}</p>` : ""}
      ${concepts(l.concepts).length ? `<div class="chips">${concepts(l.concepts).map((c) => F.conceptChip(c)).join("")}</div>` : ""}
      ${(l.cite || []).length ? `<details class="morder__src"><summary class="mono">${esc(F.S().sources)} ${l.cite.length}</summary>${l.cite.map((c) => `<p class="dial__cite">${esc(c)}</p>`).join("")}</details>` : ""}</li>`).join("")}</ol>`;

  /* ---------- the lexicon, by group ---------- */
  const lexicon = (G, groups, sel) => `<div class="mgroups">${groups.map((g) => { const vs = G.inGroup[g.id] || [];
    return vs.length ? `<section class="mgroup" style="--lh:${G.hue(g.id)}"><h3 class="mlane__h"><span class="lane-dot"></span>${esc(F.nm(g))}<small class="mono">${vs.length}</small></h3>
      <p class="mlane__desc">${esc(F.L(g, "desc"))}</p>
      <ul class="mverbs">${vs.map((v) => `<li${v.id === sel ? ' class="is-sel"' : ""}><a href="#/verb/${esc(v.id)}"><span class="mverb__n${v.key ? " is-key" : ""}">${esc(F.nm(v))}</span> <span class="mverb__zh">${esc(F.nm2(v))}</span>
        <span class="mverb__d">${esc(F.L(v, "def").split(/(?<=[.。;；])\s*/)[0])}</span></a></li>`).join("")}</ul></section>` : ""; }).join("")}</div>`;

  /* ---------- the anatomy: verbs × dimensions ---------- */
  function anatomy(G, verbs, dsel) {
    const S = F.S();
    const cell = (v, d) => { const ids = [].concat((v.dims || {})[d.id] || []); return ids.map((id) => { const x = G.val[d.id][id]; return x ? `<span class="vval" style="--vi:${valIndex(G, d.id, id)}">${esc(F.nm(x))}</span>` : ""; }).join(" "); };
    return `<div class="matrix__scroll" tabindex="0" role="region" aria-label="${esc(S.mf_anatomy)}"><table class="matrix matrix--meta">
      <thead><tr><td class="matrix__corner"><span class="mono">${esc(S.mf_corner)}</span></td>
        ${G.dims.map((d) => `<th scope="col"${d.id === dsel ? ' class="is-col"' : ""} title="${esc(F.L(d, "desc"))}"><span>${esc(F.nm(d))}</span></th>`).join("")}</tr></thead>
      <tbody>${verbs.map((v) => `<tr><th scope="row"><a href="#/verb/${esc(v.id)}"><span class="lane-dot" style="--lh:${G.hue(v.group)}"></span>${esc(F.nm(v))} <small>${esc(F.nm2(v))}</small></a></th>
        ${G.dims.map((d) => `<td${d.id === dsel ? ' class="is-col"' : ""}>${cell(v, d)}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`;
  }

  const dimsKey = (G) => `<div class="vocabs">${G.dims.map((d) => `<div class="vocab"><h3 class="vocab__h mono">${esc(F.nm(d))}</h3><p class="muted">${esc(F.L(d, "desc"))}</p>
    <p class="chips">${d.values.map((x, i) => `<span class="vval" style="--vi:${i}" title="${esc(F.L(x, "desc"))}">${esc(F.nm(x))}</span>`).join(" ")}</p></div>`).join("")}</div>`;

  F.views.meta = (r) => {
    const S = F.S();
    const head = F.head(esc(S.nav_meta), esc(S.mf_lede));
    if (!F.G) return { title: S.nav_meta, nav: "meta", html: head + F.loading() };
    const G = index();
    if (!G || !G.verbs.length) return { title: S.nav_meta, nav: "meta", html: head + F.writing(S.nav_meta) };
    const sel = r.name === "verb" ? r.args[0] : "";
    const v = sel && G.verb[sel];
    if (sel && !v) return F.views.notfound();
    const gsel = G.group[r.q.get("g")] ? r.q.get("g") : "";
    const base = sel ? `#/verb/${encodeURIComponent(sel)}` : "#/meta";
    const q = (patch) => F.withQ(base, { g: gsel, ...patch });
    const groups = gsel ? [G.group[gsel]] : G.groups;
    const shown = G.verbs.filter((x) => !gsel || x.group === gsel);
    const chips = `<div class="chips lanechips"><span class="term__lab mono">${esc(S.mf_groups)}</span>${F.chipLink(q({ g: "" }), esc(S.all), !gsel)}${G.groups.map((g) => F.chipLink(q({ g: g.id === gsel ? "" : g.id }), esc(F.nm(g)), g.id === gsel, (G.inGroup[g.id] || []).length)).join("")}</div>`;
    const toc = `<nav class="mtoc mono" aria-label="${esc(S.mf_parts)}"><a href="#/meta" data-jump="mf-capacity">${esc(S.mf_capacity)}</a><a href="#/meta" data-jump="mf-orders">${esc(S.mf_orders)}</a><a href="#/meta" data-jump="mf-ladder">${esc(S.mf_ladder)}</a><a href="#/meta" data-jump="mf-verbs">${esc(S.mf_verbs)}</a><a href="#/meta" data-jump="mf-anatomy">${esc(S.mf_anatomy)}</a></nav>`;
    const used = new Set([...G.verbs, ...G.levels, ...G.orders].flatMap((x) => x.concepts || []));
    const dists = (F.G.distinctions || []).map((x) => [x, x.terms.filter((t) => used.has(t)).length]).filter(([x, n]) => n >= 2 || ["meta", "capacity"].includes(F.G.famOfDist(x)))
      .sort((a, b) => b[1] - a[1]).map(([x]) => x);
    const distHtml = dists.length ? F.section(esc(S.mf_tables), `<div class="chips">${dists.map((x) => `<a class="chip" href="#/distinction/${esc(x.id)}">${esc(F.nm(x))}</a>`).join("")}</div>`, { n: dists.length, id: "mf-tables" }) : "";
    const capConcepts = (F.G.concepts || []).filter((c) => c.family === "capacity" || c.family === "meta");
    return {
      title: v ? `${F.nm(v)} · ${S.nav_meta}` : S.nav_meta, nav: "meta", keepScroll: !!sel || r.q.toString() !== "", focus: v ? "#mp-title" : "",
      html: head + `<p class="count mono">${esc(S.mf_count(G.verbs.length, G.groups.length, G.levels.length, G.orders.length))}</p>` + toc +
        (v ? panel(v, G) : "") +
        F.section(esc(S.mf_capacity), `<div class="mintro">${S.mf_intro.map((p) => `<p>${esc(p)}</p>`).join("")}</div>${capConcepts.length ? `<div class="chips">${capConcepts.map((c) => F.conceptChip(c)).join("")}</div>` : ""}`, { id: "mf-capacity" }) +
        (G.orders.length ? F.section(esc(S.mf_orders), `<p class="sec__lede">${esc(S.mf_orders_lede)}</p>` + orders(G), { n: G.orders.length, id: "mf-orders" }) : "") +
        (G.levels.length ? F.section(esc(S.mf_ladder), `<p class="sec__lede">${esc(S.mf_ladder_lede)}</p>` + ladder(G), { n: G.levels.length, id: "mf-ladder" }) : "") +
        F.section(esc(S.mf_verbs), `<p class="sec__lede">${esc(S.mf_verbs_lede)}</p>` + chips + lexicon(G, groups, sel), { n: shown.length, id: "mf-verbs" }) +
        F.section(esc(S.mf_anatomy), `<p class="sec__lede">${esc(S.mf_anatomy_lede)}</p>` + anatomy(G, shown) + `<details class="treehelp"><summary class="mono">${esc(S.mf_dims_key)}</summary>${dimsKey(G)}</details>`, { n: shown.length, id: "mf-anatomy" }) +
        distHtml,
    };
  };
  F.views.verb = F.views.meta;
})();
