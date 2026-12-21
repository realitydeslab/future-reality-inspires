/* views-lineage.js: the family tree of masters and schools of speculative, critical, fictional and frictional design, each read
   as a kind of research through design (RTD). Data: glossary.json → lineage {branches, schools, links, teleologies, rtd}.
   The tree reuses the method tree's renderer (F.treeSvg) with its own lanes (branches), time scale (1900–2030, the years
   after 1990 widest) and links (#/school/<id>). Below it: a schools × teleology / RTD table, and the two vocabularies. */
(() => {
  "use strict";
  const F = window.FRI;
  const { esc } = F;

  const HUES = [255, 15, 150, 315, 80, 200, 345, 115, 285, 45, 185, 230, 0, 100, 270, 60, 330];
  let LG = null, LGsrc = null;
  /** index the lineage part of the glossary once */
  const index = () => {
    const g = F.G && F.G.lineage;
    if (!g) return null;
    if (LGsrc === g) return LG;
    const by = (a) => Object.fromEntries((a || []).map((x) => [x.id, x]));
    const tup = (a) => (a || []).map((x) => (Array.isArray(x) ? { id: x[0], en: x[1], zh: x[2], desc_en: x[3], desc_zh: x[4] } : x));
    const G = { branches: tup(g.branches), schools: g.schools || [], links: g.links || [], tel: tup(g.teleologies), rtd: tup(g.rtd) };
    G.branch = by(G.branches); G.method = by(G.schools); G.telo = by(G.tel); G.rtdOf = by(G.rtd);
    const ids = new Set(G.schools.map((s) => s.id));
    G.schools.forEach((s) => { s.parents = (s.parents || []).filter((p) => ids.has(p)); s.weak = (s.weak || []).filter((p) => ids.has(p)); });
    G.children = {}; G.weakChildren = {};
    G.schools.forEach((s) => { s.parents.forEach((p) => (G.children[p] = G.children[p] || []).push(s.id)); s.weak.forEach((p) => (G.weakChildren[p] = G.weakChildren[p] || []).push(s.id)); });
    G.hue = (b) => { const i = G.branches.findIndex((x) => x.id === b); return HUES[(i < 0 ? 0 : i) % HUES.length]; };
    LG = G; LGsrc = g;
    return G;
  };
  F.lineageGraph = index;

  const ent = (id) => F.peopleById[id] || F.orgById[id] || (LG && LG.method[id]);
  const entChip = (id) => {
    if (F.peopleById[id]) return F.personChip(F.peopleById[id]);
    if (F.orgById[id]) return F.groupChip ? F.groupChip(F.orgById[id]) : `<a class="chip" href="#/group/${esc(id)}">${esc(F.orgById[id].name)}</a>`;
    if (LG && LG.method[id]) return schoolChip(LG.method[id]);
    return `<span class="chip chip--plain">${esc(id)}</span>`;
  };
  const schoolChip = (s) => (s ? `<a class="chip chip--method" href="#/school/${esc(s.id)}" style="--lh:${LG.hue(s.lane)}">${esc(F.nm(s))}<small class="mono">${esc(F.yr(s.year))}</small></a>` : "");
  const vocabChip = (x, kind) => (x ? `<a class="chip chip--plain" href="${F.withQ("#/lineage", { [kind]: x.id })}" title="${esc(F.L(x, "desc"))}">${esc(F.nm(x))}</a>` : "");
  const KIND = {
    en: { "studied-with": "studied at / with", taught: "taught", "worked-in": "worked in", "co-authored": "with", founded: "founded", "cites-as-origin": "cites as origin", influenced: "influenced" },
    zh: { "studied-with": "求学于", taught: "教过", "worked-in": "任职于", "co-authored": "合作", founded: "创立", "cites-as-origin": "以其为源头", influenced: "影响了" },
  };
  const kindLabel = (k) => (F.zh() ? KIND.zh : KIND.en)[k] || k;

  /* ---------- quality bars for one school ---------- */
  function qualityBars(s) {
    const G = F.G, q = s.quality || {};
    const rows = (G.qualities || []).filter((x) => q[x.id] !== undefined);
    if (!rows.length) return "";
    return `<div class="qbars">${rows.map((x) => `<a class="qbar" href="#/qualities?q=${esc(x.id)}" title="${esc(F.L(x, "ask"))}">
      <span class="qbar__n">${esc(F.nm(x))}</span><span class="qbar__low mono">${esc(F.L(x, "low"))}</span>
      <span class="qbar__track" role="img" aria-label="${esc(`${F.nm(x)}: ${q[x.id]} / 3`)}">${[0, 1, 2, 3].map((k) => `<i class="${k === q[x.id] ? "on" : ""}"></i>`).join("")}</span>
      <span class="qbar__high mono">${esc(F.L(x, "high"))}</span></a>`).join("")}</div>`;
  }

  /* ---------- the school panel ---------- */
  function panel(s, G) {
    const S = F.S();
    const b = G.branch[s.lane];
    const kids = G.children[s.id] || [], wk = G.weakChildren[s.id] || [];
    const chips = (ids) => ids.map((id) => G.method[id]).filter(Boolean).map(schoolChip).join("");
    const books = (s.books || []).map((id) => F.workById[id]).filter(Boolean);
    const people = (s.people || []).map((id) => F.peopleById[id]).filter(Boolean);
    const orgs = (s.orgs || []).map((id) => F.orgById[id]).filter(Boolean);
    const methods = F.G ? (s.methods || []).map((id) => F.G.method[id]).filter(Boolean) : [];
    const mine = new Set([s.id, ...(s.people || []), ...(s.orgs || [])]);
    const links = G.links.filter((l) => mine.has(l.a) || mine.has(l.b));
    const row = (lab, body) => (body ? `<div class="term__rel"><span class="term__lab mono">${esc(lab)}</span><span class="chips">${body}</span></div>` : "");
    return `<article class="mpanel" style="--lh:${G.hue(s.lane)}" aria-labelledby="mp-title">
      <a class="mpanel__close mono" href="#/lineage" aria-label="${esc(S.close)}">✕</a>
      <p class="mpanel__lane mono"><span class="lane-dot"></span>${esc(b ? F.nm(b) : "")}</p>
      <h1 class="mpanel__title" id="mp-title" tabindex="-1">${esc(F.nm(s))}</h1>${F.nm2(s) ? `<p class="fhead__alt">${esc(F.nm2(s))}</p>` : ""}
      <p class="mpanel__when mono">${esc(F.yr(s.year))}${s.until ? `–${esc(F.yr(s.until))}` : ""}${F.L(s, "base") ? ` · ${esc(F.L(s, "base"))}` : ""}${s.year_note ? ` · ${esc(s.year_note)}` : ""}</p>
      ${s.by ? `<p class="mpanel__by">${esc(s.by)}</p>` : ""}
      <p class="mpanel__desc">${esc(F.L(s, "desc"))}</p>
      ${row(S.teleology, (s.teleology || []).map((t) => vocabChip(G.telo[t], "t")).join(""))}
      ${F.L(s, "teleology_note") ? `<p class="term__note">${esc(F.L(s, "teleology_note"))}</p>` : ""}
      ${row(S.rtd_type, (s.rtd || []).map((t) => vocabChip(G.rtdOf[t], "r")).join(""))}
      ${F.L(s, "rtd_note") ? `<p class="term__note">${esc(F.L(s, "rtd_note"))}</p>` : ""}
      ${s.quality ? `<div class="mpanel__q"><span class="term__lab mono">${esc(S.quality_of_spec)}</span>${F.L(s, "quality_note") ? `<p class="term__note">${esc(F.L(s, "quality_note"))}</p>` : ""}${qualityBars(s)}<p class="muted mono qbar__cap">${esc(S.site_reading)}</p></div>` : ""}
      ${F.L(s, "venue") ? `<p class="term__note"><span class="term__lab mono">${esc(S.venue)}</span> ${esc(F.L(s, "venue"))}</p>` : ""}
      ${row(S.grew_from, chips(s.parents))}${row(S.influenced_by, chips(s.weak || []))}${row(S.led_to, chips(kids))}${row(S.influenced, chips(wk))}
      ${row(S.masters, people.map(F.personChip).join(""))}
      ${row(S.nav_groups, orgs.map((o) => (F.groupChip ? F.groupChip(o) : `<a class="chip" href="#/group/${esc(o.id)}">${esc(o.name)}</a>`)).join(""))}
      ${row(S.nav_methods, methods.map(F.methodChip).join(""))}
      ${books.length ? `<div class="mpanel__works"><span class="term__lab mono">${esc(S.key_books)}</span>${books.map(F.workLine).join("")}</div>` : ""}
      ${(s.cite || []).length ? `<div class="dial__src"><span class="term__lab mono">${esc(S.sources)}</span>${s.cite.map((c) => `<p class="dial__cite">${esc(c)}</p>`).join("")}</div>` : ""}
      ${links.length ? `<div class="mpanel__links"><span class="term__lab mono">${esc(S.lineage_links)}</span><ul class="llinks">${links.map((l) => { const a = ent(l.a), bb = ent(l.b);
        return `<li>${entChip(l.a)} <span class="mono llinks__k">${esc(kindLabel(l.kind))}</span> ${entChip(l.b)} <span class="mono muted">${esc(String(l.year || ""))}</span>${F.L(l, "note") ? ` <span class="muted">${esc(F.L(l, "note"))}</span>` : ""}${a && bb ? "" : ""}</li>`; }).join("")}</ul></div>` : ""}
    </article>`;
  }

  /* ---------- schools × teleology / RTD table ---------- */
  function table(G, list, tsel, rsel) {
    const S = F.S();
    const dot = (on, main) => `<span class="sdot sdot--${on ? (main ? 3 : 2) : 0}"></span>`;
    return `<div class="matrix__scroll" tabindex="0" role="region" aria-label="${esc(S.telo_table)}"><table class="matrix matrix--lineage">
      <thead><tr><td class="matrix__corner"><span class="mono">${esc(S.telo_corner)}</span></td>
        ${G.tel.map((t) => `<th scope="col"${t.id === tsel ? ' class="is-col"' : ""}><a href="${F.withQ("#/lineage", { t: t.id === tsel ? "" : t.id })}" title="${esc(F.L(t, "desc"))}"><span>${esc(F.nm(t))}</span></a></th>`).join("")}
        <th class="matrix__gap" aria-hidden="true"></th>
        ${G.rtd.map((t) => `<th scope="col" class="matrix__rtd${t.id === rsel ? " is-col" : ""}"><a href="${F.withQ("#/lineage", { r: t.id === rsel ? "" : t.id })}" title="${esc(F.L(t, "desc"))}"><span>${esc(F.nm(t))}</span></a></th>`).join("")}</tr></thead>
      <tbody>${list.map((s) => `<tr><th scope="row"><a href="#/school/${esc(s.id)}"><span class="lane-dot" style="--lh:${G.hue(s.lane)}"></span>${esc(F.nm(s))} <small class="mono">${esc(F.yr(s.year))}</small></a></th>
        ${G.tel.map((t) => { const i = (s.teleology || []).indexOf(t.id); return `<td${t.id === tsel ? ' class="is-col"' : ""}>${dot(i >= 0, i === 0)}</td>`; }).join("")}
        <td class="matrix__gap"></td>
        ${G.rtd.map((t) => `<td${t.id === rsel ? ' class="is-col"' : ""}>${dot((s.rtd || []).includes(t.id), true)}</td>`).join("")}</tr>`).join("")}</tbody></table></div>
      <p class="legend-inline mono">${dot(true, true)} ${esc(S.telo_main)} &nbsp; ${dot(true, false)} ${esc(S.telo_also)}</p>`;
  }

  const vocab = (title, list) => `<div class="vocab"><h3 class="vocab__h mono">${esc(title)}</h3><dl>${list.map((x) => `<div><dt>${esc(F.nm(x))}${F.nm2(x) ? ` <small>${esc(F.nm2(x))}</small>` : ""}</dt><dd>${esc(F.L(x, "desc"))}</dd></div>`).join("")}</dl></div>`;

  /* ---------- list by branch (phones, and the accessible fallback) ---------- */
  function branchList(G, branches, sel) {
    return `<div class="mlanes">${branches.map((b) => { const ss = G.schools.filter((s) => s.lane === b.id).sort((a, c) => a.year - c.year);
      return ss.length ? `<section class="mlane" style="--lh:${G.hue(b.id)}"><h2 class="mlane__h"><span class="lane-dot"></span>${esc(F.nm(b))}<small class="mono">${ss.length}</small></h2>
        <p class="mlane__desc">${esc(F.L(b, "desc"))}</p>
        <ol class="mlane__list">${ss.map((s) => `<li${s.id === sel ? ' class="is-sel"' : ""}><a href="#/school/${esc(s.id)}"><span class="mono mlane__y">${esc(F.yr(s.year))}</span><span class="mlane__n${s.key ? " is-key" : ""}">${esc(F.nm(s))}</span>
          <span class="mlane__by">${esc(s.by || "")}</span>${s.parents.length ? `<span class="mlane__from mono">← ${esc(s.parents.map((p) => F.nm(G.method[p])).join(", "))}</span>` : ""}</a></li>`).join("")}</ol></section>` : ""; }).join("")}</div>`;
  }

  F.views.lineage = (r) => {
    const S = F.S();
    const head = F.head(esc(S.masters_tree), esc(S.lineage_lede), F.methodsSubnav("lineage"));
    if (!F.G) return { title: S.masters_tree, nav: "methods", html: head + F.loading() };
    const G = index();
    if (!G || !G.schools.length) return { title: S.masters_tree, nav: "methods", html: head + F.writing(S.masters_tree) };
    const sel = r.name === "school" ? r.args[0] : "";
    const s = sel && G.method[sel];
    if (sel && !s) return F.views.notfound();
    const tsel = G.telo[r.q.get("t")] ? r.q.get("t") : "", rsel = G.rtdOf[r.q.get("r")] ? r.q.get("r") : "";
    const marks = tsel || rsel ? new Set(G.schools.filter((x) => (!tsel || (x.teleology || []).includes(tsel)) && (!rsel || (x.rtd || []).includes(rsel))).map((x) => x.id)) : null;
    const mode = r.q.get("view") || (innerWidth < 760 ? "list" : "tree");
    const z = [1, 1.5, 2].includes(+r.q.get("z")) ? +r.q.get("z") : 1;
    const base = sel ? `#/school/${encodeURIComponent(sel)}` : "#/lineage";
    const q = (patch) => F.withQ(base, { view: r.q.get("view") || "", z: z === 1 ? "" : z, t: tsel, r: rsel, ...patch });
    const tools = `<div class="toolbar toolbar--tree">
      <div class="seg" role="group" aria-label="${esc(S.display)}"><a class="seg__a" href="${q({ view: "tree" })}"${mode === "tree" ? ' aria-current="true"' : ""}>${esc(S.as_tree)}</a><a class="seg__a" href="${q({ view: "list" })}"${mode === "list" ? ' aria-current="true"' : ""}>${esc(S.as_list)}</a></div>
      ${mode === "tree" ? `<div class="seg" role="group" aria-label="${esc(S.zoom)}">${[1, 1.5, 2].map((k) => `<a class="seg__a mono" href="${q({ z: k === 1 ? "" : k })}"${k === z ? ' aria-current="true"' : ""}>${k}×</a>`).join("")}</div>
      <span class="legend-inline mono"><svg width="34" height="10" aria-hidden="true"><path d="M2 5H32" class="lg-solid"/></svg>${esc(S.grew_from)} <svg width="34" height="10" aria-hidden="true"><path d="M2 5H32" class="lg-weak"/></svg>${esc(S.influenced_by)} <svg width="16" height="14" aria-hidden="true"><circle cx="8" cy="7" r="6" class="lg-key"/></svg>${esc(S.key_school)}</span>` : ""}</div>`;
    const filt = `<div class="chips lanechips"><span class="term__lab mono">${esc(S.teleology)}</span>${F.chipLink(q({ t: "" }), esc(S.all), !tsel)}${G.tel.map((t) => F.chipLink(q({ t: t.id === tsel ? "" : t.id }), esc(F.nm(t)), t.id === tsel, G.schools.filter((x) => (x.teleology || []).includes(t.id)).length)).join("")}</div>
      <div class="chips lanechips"><span class="term__lab mono">${esc(S.rtd_type)}</span>${F.chipLink(q({ r: "" }), esc(S.all), !rsel)}${G.rtd.map((t) => F.chipLink(q({ r: t.id === rsel ? "" : t.id }), esc(F.nm(t)), t.id === rsel, G.schools.filter((x) => (x.rtd || []).includes(t.id)).length)).join("")}</div>`;
    let body;
    if (mode === "list") body = branchList(G, G.branches, sel);
    else {
      const avail = Math.max(640, (F.$("#main") ? F.$("#main").clientWidth : innerWidth) - (innerWidth < 760 ? 120 : 220) - (s && innerWidth >= 1200 ? 400 : 0) - 240);
      const { L, svg } = F.treeSvg(G.schools, G.branches, avail * z, { sel, marks, scale: F.lineageScale, hue: G.hue, href: (id) => `#/school/${id}`, cls: "tree--lineage", note: S.compressed_1960, aria: S.lineage_aria });
      body = `<div class="treewrap${marks ? " has-marks" : ""}"><div class="treelabels" aria-hidden="true"><div style="height:30px"></div>${L.lanes.map((b) => `<div class="treelabel" style="height:${b.y1 - b.y0}px;--lh:${G.hue(b.lane.id)}"><span class="lane-dot"></span><span>${esc(F.nm(b.lane))}</span></div>`).join("")}</div>
        <div class="treescroll" tabindex="-1">${svg}</div></div>
        <details class="treehelp"><summary class="mono">${esc(S.how_to_read)}</summary><p>${esc(S.lineage_help)}</p></details>`;
    }
    const list = marks ? G.schools.filter((x) => marks.has(x.id)) : G.schools;
    const sorted = [...list].sort((a, c) => G.branches.findIndex((b) => b.id === a.lane) - G.branches.findIndex((b) => b.id === c.lane) || a.year - c.year);
    const people = new Set(G.schools.flatMap((x) => x.people || []));
    return {
      title: s ? `${F.nm(s)} · ${S.masters_tree}` : S.masters_tree, nav: "methods", keepScroll: !!sel || r.q.toString() !== "",
      focus: s ? "#mp-title" : "",
      html: head + `<p class="count mono">${esc(S.n_schools(G.schools.length, G.branches.length, people.size))}</p>` + tools + filt +
        `<div class="methods${s ? " has-panel" : ""}">${s ? panel(s, G) : ""}<div class="methods__main">${body}</div></div>` +
        F.section(esc(S.telo_table), `<p class="sec__lede">${esc(S.telo_lede)}</p>` + table(G, sorted, tsel, rsel), { n: sorted.length, id: "teleology" }) +
        F.section(esc(S.vocab_title), `<div class="vocabs">${vocab(S.teleology, G.tel)}${vocab(S.rtd_type, G.rtd)}</div>`),
      after: () => {
        const svg = F.$(".tree--lineage");
        if (!svg) return;
        const keep = () => F.highlight(svg, sel || "", G);
        svg.addEventListener("mouseover", (e) => { const n = e.target.closest(".node"); if (n) F.highlight(svg, n.dataset.id, G); });
        svg.addEventListener("mouseleave", keep);
        svg.addEventListener("focusin", (e) => { const n = e.target.closest(".node"); if (n) F.highlight(svg, n.dataset.id, G); });
        svg.addEventListener("focusout", (e) => { if (!svg.contains(e.relatedTarget)) keep(); });
        keep();
        const sc = F.$(".treescroll");
        const target = sel ? F.$(`.node[data-id="${CSS.escape(sel)}"] circle`, svg) : null;
        if (sc && target) sc.scrollLeft = Math.max(0, +target.getAttribute("cx") - sc.clientWidth / 2);
      },
    };
  };
  F.views.school = F.views.lineage;
})();
