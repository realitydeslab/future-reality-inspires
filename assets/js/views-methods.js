/* views-methods.js: the family tree of methods (drawn here as SVG), the method panel, the list by lane (accessible fallback
   and phone layout), the qualities of speculation and the methods × qualities matrix.

   Tree layout: lanes are horizontal bands (order from the data). Time runs left to right on a piecewise scale that gives
   1945–2030 most of the width and compresses everything before 1900 (BCE nodes included). Inside a lane, nodes are packed into
   rows greedily so that no two labels overlap: a node goes into the first row whose last label ends before it starts. */
(() => {
  "use strict";
  const F = window.FRI;
  const { esc } = F;

  /* ---------- time scale ---------- */
  // methods: BCE to 1500 and 1500–1900 compressed; 1945–2030 takes most of the width
  const scale = (YB, XB, TICKS, B) => ({ TICKS, B, xOf: (y, W) => {
    y = Math.max(YB[0], Math.min(YB[YB.length - 1], y));
    for (let i = 1; i < YB.length; i++) if (y <= YB[i]) return W * (XB[i - 1] + ((y - YB[i - 1]) / (YB[i] - YB[i - 1])) * (XB[i] - XB[i - 1]));
    return W;
  } });
  const METHOD_SCALE = scale([-2000, -1000, 0, 1000, 1500, 1800, 1900, 1945, 2030], [0, 0.07, 0.13, 0.19, 0.24, 0.3, 0.36, 0.44, 1],
    [-1000, 0, 1000, 1500, 1800, 1900, 1945, 1960, 1970, 1980, 1990, 2000, 2010, 2020, 2030], [1500, 1945]);
  // when every shown method is older than 1900 (the ancient lanes on their own), spread the old centuries over the width
  const OLD_SCALE = scale([-2000, -1000, -500, 0, 500, 1000, 1500, 1800, 1920], [0, 0.14, 0.26, 0.38, 0.5, 0.62, 0.76, 0.92, 1],
    [-1500, -1000, -500, 0, 500, 1000, 1300, 1500, 1600, 1700, 1800, 1900], [-2000, -2000]);
  F.methodScale = (ms) => (ms.length && ms.every((m) => m.year < 1900) ? OLD_SCALE : METHOD_SCALE);
  F.lineageScale = scale([1900, 1960, 1990, 2030], [0, 0.1, 0.32, 1], [1920, 1960, 1970, 1980, 1990, 1995, 2000, 2005, 2010, 2015, 2020, 2025, 2030], [1960, 1990]);
  let xOf = METHOD_SCALE.xOf;

  /* ---------- text width for labels ---------- */
  const cv = document.createElement("canvas").getContext("2d");
  const FONT = '"NeueMontreal","Helvetica Neue",Arial,"PingFang SC","Hiragino Sans GB","Noto Sans CJK SC","Microsoft YaHei",sans-serif';
  const tw = (s, key) => { cv.font = `${key ? 600 : 400} ${key ? 12.5 : 11.5}px ${FONT}`; return cv.measureText(s).width; };
  const label = (m) => F.trim(F.nm(m), F.zh() ? 14 : 30);

  F.treeLayout = (methods, lanes, plotW, opt = {}) => {
    xOf = (opt.scale || METHOD_SCALE).xOf;
    const hue = opt.hue || F.laneHue;
    const ROW = 22, PADT = 16, PADB = 12, AXIS = 30, RIGHT = 230;
    const pos = {};
    const laneBoxes = [];
    let y = AXIS;
    lanes.forEach((l) => {
      const ns = methods.filter((m) => m.lane === l.id).sort((a, b) => a.year - b.year || (b.key ? 1 : 0) - (a.key ? 1 : 0));
      const rows = [];
      ns.forEach((m) => {
        const r = m.key ? 6 : 4;
        const x = 14 + xOf(m.year, plotW);
        const w = tw(label(m), m.key) + r + 8;
        let i = rows.findIndex((end) => end + 10 < x - r);
        if (i < 0) { i = rows.length; rows.push(0); }
        rows[i] = x + w;
        pos[m.id] = { x, row: i, r, lane: l.id };
      });
      const h = PADT + Math.max(1, rows.length) * ROW + PADB;
      ns.forEach((m) => { pos[m.id].y = y + PADT + pos[m.id].row * ROW + ROW / 2 - 3; });
      laneBoxes.push({ lane: l, y0: y, y1: y + h });
      y += h;
    });
    return { pos, lanes: laneBoxes, W: plotW + 14 + RIGHT, H: y + 8, plotW };
  };

  const edgePath = (a, b) => {
    const x1 = a.x + a.r, y1 = a.y, x2 = b.x - b.r, y2 = b.y;
    const dx = Math.max(24, Math.abs(x2 - x1) / 2);
    return `M${x1.toFixed(1)} ${y1.toFixed(1)}C${(x1 + dx).toFixed(1)} ${y1.toFixed(1)} ${(x2 - dx).toFixed(1)} ${y2.toFixed(1)} ${x2.toFixed(1)} ${y2.toFixed(1)}`;
  };

  F.treeSvg = (methods, lanes, plotW, { sel = "", marks = null, scale: sc = METHOD_SCALE, hue = F.laneHue, href = (id) => `#/method/${id}`, cls = "", note = F.S().compressed, aria = F.S().tree_aria } = {}) => {
    const L = F.treeLayout(methods, lanes, plotW, { scale: sc, hue });
    const TICKS = sc.TICKS;
    const { pos } = L;
    const shown = methods.filter((m) => pos[m.id]);
    const edges = [];
    shown.forEach((m) => {
      m.parents.forEach((p) => { if (pos[p]) edges.push([p, m.id, "solid"]); });
      (m.weak || []).forEach((p) => { if (pos[p]) edges.push([p, m.id, "weak"]); });
    });
    const x1900 = 14 + xOf(sc.B[0], plotW), x1945 = 14 + xOf(sc.B[1], plotW);
    const ticks = TICKS.map((t) => { const x = 14 + xOf(t, plotW); return `<g class="tick${t === sc.B[1] ? " tick--b" : ""}"><line x1="${x}" x2="${x}" y1="22" y2="${L.H}"/><text x="${x}" y="15" text-anchor="middle">${esc(F.yr(t))}</text></g>`; });
    // drop tick labels that would collide
    let last = -99; const tk = TICKS.map((t, i) => { const x = 14 + xOf(t, plotW); const ok = x - last > (String(F.yr(t)).length > 5 ? 58 : 38); if (ok) last = x; return ok ? ticks[i] : ""; }).join("");
    return { L, svg: `<svg class="tree${cls ? " " + cls : ""}" width="${L.W}" height="${L.H}" viewBox="0 0 ${L.W} ${L.H}" role="group" aria-label="${esc(aria)}">
      <g class="tree__lanes">${L.lanes.map((b, i) => `<rect class="lane${i % 2 ? " lane--odd" : ""}" style="--lh:${hue(b.lane.id)}" x="0" y="${b.y0}" width="${L.W}" height="${b.y1 - b.y0}"/>`).join("")}</g>
      <rect class="tree__comp" x="0" y="22" width="${x1900}" height="${L.H - 22}"/>
      <text class="tree__note" x="${(x1900 / 2).toFixed(0)}" y="${L.H - 6}" text-anchor="middle">${esc(note)}</text>
      <g class="tree__ticks">${tk}</g>
      ${sc.B[0] === sc.B[1] ? "" : `<line class="tree__1945" x1="${x1945}" x2="${x1945}" y1="22" y2="${L.H}"/>`}
      <g class="tree__edges">${edges.map(([a, b, k]) => `<path class="edge edge--${k}" data-a="${esc(a)}" data-b="${esc(b)}" d="${edgePath(pos[a], pos[b])}"/>`).join("")}</g>
      <g class="tree__nodes">${shown.map((m) => { const p = pos[m.id];
        return `<a class="node${m.key ? " node--key" : ""}${m.id === sel ? " is-sel" : ""}${marks && marks.has(m.id) ? " is-mark" : ""}" href="${esc(href(m.id))}" data-id="${esc(m.id)}" style="--lh:${hue(m.lane)}" aria-label="${esc(`${F.nm(m)}, ${F.yr(m.year)}`)}">
          <circle cx="${p.x.toFixed(1)}" cy="${p.y.toFixed(1)}" r="${p.r}"/><text x="${(p.x + p.r + 5).toFixed(1)}" y="${(p.y + 4).toFixed(1)}">${esc(label(m))}</text><title>${esc(`${F.nm(m)} · ${F.yr(m.year)} · ${m.by || ""}`)}</title></a>`; }).join("")}</g>
    </svg>` };
  };

  /** lineage of a node: itself, its ancestors and its descendants (solid and dashed links) */
  F.lineage = (id, G = F.G) => {
    const out = new Set([id]);
    const up = (x) => { const m = G.method[x]; if (!m) return; [...m.parents, ...(m.weak || [])].forEach((p) => { if (!out.has(p)) { out.add(p); up(p); } }); };
    const down = (x) => [...(G.children[x] || []), ...(G.weakChildren[x] || [])].forEach((c) => { if (!out.has(c)) { out.add(c); down(c); } });
    up(id); down(id);
    return out;
  };
  F.lineageEdges = (id, G = F.G) => {
    const up = new Set([id]), down = new Set([id]);
    const u = (x) => { const m = G.method[x]; if (m) [...m.parents, ...(m.weak || [])].forEach((p) => { if (!up.has(p)) { up.add(p); u(p); } }); };
    const d = (x) => [...(G.children[x] || []), ...(G.weakChildren[x] || [])].forEach((c) => { if (!down.has(c)) { down.add(c); d(c); } });
    u(id); d(id);
    return (a, b) => (up.has(a) && up.has(b)) || (down.has(a) && down.has(b));
  };
  F.highlight = highlight;
  function highlight(svg, id, G = F.G) {
    if (!svg) return;
    if (!id) { svg.classList.remove("is-hl"); F.$$(".on", svg).forEach((e) => e.classList.remove("on")); return; }
    const set = F.lineage(id, G), onEdge = F.lineageEdges(id, G);
    svg.classList.add("is-hl");
    F.$$(".node", svg).forEach((n) => n.classList.toggle("on", set.has(n.dataset.id)));
    F.$$(".edge", svg).forEach((e) => e.classList.toggle("on", onEdge(e.dataset.a, e.dataset.b)));
  }

  /* a small static slice of the tree for the atlas door: a few lanes, 1945 on, dots and links only */
  F.treeSlice = (laneIds) => {
    const G = F.G; if (!G || !G.methods.length) return "";
    const W = 320, H = 160;
    const ms = G.methods.filter((m) => laneIds.includes(m.lane) && m.year >= 1945);
    const li = (l) => laneIds.indexOf(l);
    const used = {};
    const pos = {};
    ms.sort((a, b) => a.year - b.year).forEach((m) => {
      const x = 12 + ((m.year - 1945) / 85) * (W - 24);
      const band = li(m.lane);
      const k = `${band}:${Math.round(x / 18)}`;
      used[k] = (used[k] || 0) + 1;
      pos[m.id] = { x, y: 20 + band * 48 + ((used[k] - 1) % 3) * 13 };
    });
    const edges = ms.flatMap((m) => [...m.parents.map((p) => [p, m.id, ""]), ...(m.weak || []).map((p) => [p, m.id, " sk-dash"])]).filter(([a]) => pos[a]);
    return `<svg viewBox="0 0 ${W} ${H}" class="sketch">${laneIds.map((l, i) => `<rect x="0" y="${8 + i * 48}" width="${W}" height="44" class="sk-lane" style="--lh:${F.laneHue(l)}"/>`).join("")}
      ${edges.map(([a, b, d]) => `<path class="sk-l${d}" d="M${pos[a].x} ${pos[a].y}C${(pos[a].x + pos[b].x) / 2} ${pos[a].y} ${(pos[a].x + pos[b].x) / 2} ${pos[b].y} ${pos[b].x} ${pos[b].y}"/>`).join("")}
      ${ms.map((m) => `<circle cx="${pos[m.id].x.toFixed(1)}" cy="${pos[m.id].y}" r="${m.key ? 4.5 : 3}" class="sk-node" style="--lh:${F.laneHue(m.lane)}"/>`).join("")}</svg>`;
  };

  /* ---------- the method panel ---------- */
  function panel(m) {
    const G = F.G, S = F.S();
    const lane = G.lane[m.lane];
    const chips = (ids) => ids.map((id) => G.method[id]).filter(Boolean).map(F.methodChip).join("");
    const kids = G.children[m.id] || [], wk = G.weakChildren[m.id] || [];
    const works = (m.works || []).map((id) => F.workById[id]).filter(Boolean);
    const c = m.concept && G.concept[m.concept];
    const mo = m.model && G.model[m.model];
    const aka = F.zh() ? [...(m.aka_zh || []), ...(m.aka || [])] : m.aka || [];
    return `<article class="mpanel" style="--lh:${F.laneHue(m.lane)}" aria-labelledby="mp-title">
      <a class="mpanel__close mono" href="${F.withQ("#/methods", F.treeQuery())}" aria-label="${esc(S.close)}">✕</a>
      <p class="mpanel__lane mono"><span class="lane-dot"></span>${esc(F.nm(lane))}</p>
      <h1 class="mpanel__title" id="mp-title" tabindex="-1">${esc(F.nm(m))}</h1>${F.nm2(m) ? `<p class="fhead__alt">${esc(F.nm2(m))}</p>` : ""}
      <p class="mpanel__when mono">${esc(F.yr(m.year))}${m.until ? `–${esc(F.yr(m.until))}` : ""}${m.year_note ? ` · ${esc(m.year_note)}` : ""}</p>
      ${m.by ? `<p class="mpanel__by">${esc(m.by)}</p>` : ""}
      <p class="mpanel__desc">${esc(F.L(m, "desc"))}</p>
      ${aka.length ? `<p class="term__aka"><span class="term__lab mono">${esc(S.aka)}</span> ${esc(aka.join(" · "))}</p>` : ""}
      ${F.L(m, "note") ? `<p class="term__note"><span class="term__lab mono">${esc(S.note)}</span> ${esc(F.L(m, "note"))}</p>` : ""}
      ${m.parents.length ? `<div class="term__rel"><span class="term__lab mono">${esc(S.grew_from)}</span><span class="chips">${chips(m.parents)}</span></div>` : ""}
      ${(m.weak || []).length ? `<div class="term__rel"><span class="term__lab mono">${esc(S.influenced_by)}</span><span class="chips">${chips(m.weak)}</span></div>` : ""}
      ${kids.length ? `<div class="term__rel"><span class="term__lab mono">${esc(S.led_to)}</span><span class="chips">${chips(kids)}</span></div>` : ""}
      ${wk.length ? `<div class="term__rel"><span class="term__lab mono">${esc(S.influenced)}</span><span class="chips">${chips(wk)}</span></div>` : ""}
      ${c ? `<div class="term__rel"><span class="term__lab mono">${esc(S.glossary_term)}</span><span class="chips">${F.conceptChip(c)}</span></div>` : ""}
      ${mo ? `<div class="term__rel"><span class="term__lab mono">${esc(S.model)}</span><span class="chips">${F.modelChip(mo)}</span></div>` : ""}
      ${m.cite ? `<p class="term__src"><span class="term__lab mono">${esc(S.reference)}</span> ${esc(m.cite)}${m.url ? ` <a href="${esc(m.url)}" target="_blank" rel="noopener">${esc(S.link)} ↗</a>` : ""}</p>` : ""}
      ${works.length ? `<div class="mpanel__works"><span class="term__lab mono">${esc(S.works_on_site)}</span>${works.map(F.workLine).join("")}</div>` : ""}
    </article>`;
  }

  /* ---------- list by lane ---------- */
  function laneList(G, lanes, sel) {
    const S = F.S();
    return `<div class="mlanes">${lanes.map((l) => { const ms = G.methods.filter((m) => m.lane === l.id).sort((a, b) => a.year - b.year);
      return ms.length ? `<section class="mlane" style="--lh:${F.laneHue(l.id)}"><h2 class="mlane__h"><span class="lane-dot"></span>${esc(F.nm(l))}<small class="mono">${ms.length}</small></h2>
        <p class="mlane__desc">${esc(F.L(l, "desc"))}</p>
        <ol class="mlane__list">${ms.map((m) => `<li${m.id === sel ? ' class="is-sel"' : ""}><a href="#/method/${esc(m.id)}"><span class="mono mlane__y">${esc(F.yr(m.year))}</span><span class="mlane__n${m.key ? " is-key" : ""}">${esc(F.nm(m))}</span>
          <span class="mlane__by">${esc(m.by || "")}</span>${m.parents.length ? `<span class="mlane__from mono">← ${esc(m.parents.map((p) => F.nm(G.method[p])).filter(Boolean).join(", "))}</span>` : ""}</a></li>`).join("")}</ol></section>` : ""; }).join("")}</div>
      <p class="muted mono">${esc(S.list_note)}</p>`;
  }

  let treeQ = {};
  F.treeQuery = () => treeQ;
  const subnav = (cur) => { const S = F.S(); return `<nav class="seg seg--big" aria-label="${esc(S.nav_methods)}"><a class="seg__a" href="#/methods"${cur === "tree" ? ' aria-current="page"' : ""}>${esc(S.family_tree)}</a><a class="seg__a" href="#/lineage"${cur === "lineage" ? ' aria-current="page"' : ""}>${esc(S.masters_tree)}</a></nav>`; };
  F.methodsSubnav = subnav;

  /* ---------- the methods view (#/methods and #/method/<id>) ---------- */
  F.views.methods = (r) => {
    const S = F.S(), G = F.G;
    const head = F.head(esc(S.nav_methods), esc(S.methods_lede), subnav("tree"));
    if (!G) return { title: S.nav_methods, nav: "methods", html: head + F.loading() };
    if (!G.methods.length) return { title: S.nav_methods, nav: "methods", html: head + F.writing(S.family_tree) };
    const sel = r.name === "method" ? r.args[0] : "";
    const m = sel && G.method[sel];
    if (sel && !m) return F.views.notfound();
    const laneSel = (r.q.get("lanes") || "").split(",").filter((x) => G.lane[x]);
    const lanes = laneSel.length ? G.lanes.filter((l) => laneSel.includes(l.id)) : G.lanes;
    const mode = r.q.get("view") || (innerWidth < 760 ? "list" : "tree");
    const z = [1, 1.5, 2, 3].includes(+r.q.get("z")) ? +r.q.get("z") : 1;
    const row = r.q.get("hl") && G.matrix.find((x) => x.id === r.q.get("hl"));
    treeQ = { lanes: laneSel, view: r.q.get("view") || "", z: z === 1 ? "" : z, hl: row ? row.id : "" };
    const base = sel ? `#/method/${encodeURIComponent(sel)}` : "#/methods";
    const q = (patch) => F.withQ(base, { ...treeQ, ...patch });
    const laneChips = `<div class="chips lanechips">${F.chipLink(q({ lanes: [] }), esc(S.all_lanes), !laneSel.length)}${G.lanes.map((l) => F.chipLink(q({ lanes: laneSel.includes(l.id) ? laneSel.filter((x) => x !== l.id) : [...laneSel, l.id] }), `<span class="lane-dot" style="--lh:${F.laneHue(l.id)}"></span>${esc(F.nm(l))}`, laneSel.includes(l.id))).join("")}</div>`;
    const tools = `<div class="toolbar toolbar--tree">
      <div class="seg" role="group" aria-label="${esc(S.display)}"><a class="seg__a" href="${q({ view: "tree" })}"${mode === "tree" ? ' aria-current="true"' : ""}>${esc(S.as_tree)}</a><a class="seg__a" href="${q({ view: "list" })}"${mode === "list" ? ' aria-current="true"' : ""}>${esc(S.as_list)}</a></div>
      ${mode === "tree" ? `<div class="seg" role="group" aria-label="${esc(S.zoom)}">${[1, 1.5, 2, 3].map((k) => `<a class="seg__a mono" href="${q({ z: k === 1 ? "" : k })}"${k === z ? ' aria-current="true"' : ""}>${k}×</a>`).join("")}</div>
      <span class="legend-inline mono"><svg width="34" height="10" aria-hidden="true"><path d="M2 5H32" class="lg-solid"/></svg>${esc(S.grew_from)} <svg width="34" height="10" aria-hidden="true"><path d="M2 5H32" class="lg-weak"/></svg>${esc(S.influenced_by)} <svg width="16" height="14" aria-hidden="true"><circle cx="8" cy="7" r="6" class="lg-key"/></svg>${esc(S.key_node)}</span>` : ""}</div>`;
    const banner = row ? `<p class="banner mono">${esc(S.showing_row(F.nm(row)))} <a href="${q({ hl: "" })}">✕ ${esc(S.clear)}</a></p>` : "";
    let body;
    if (mode === "list") body = laneList(G, lanes, sel);
    else {
      const avail = Math.max(640, (F.$("#main") ? F.$("#main").clientWidth : innerWidth) - (innerWidth < 760 ? 120 : 220) - (m && innerWidth >= 1200 ? 400 : 0) - 240);
      const shown = G.methods.filter((x) => lanes.some((l) => l.id === x.lane));
      const { L, svg } = F.treeSvg(G.methods, lanes, avail * z, { sel, marks: row ? new Set(row.methods) : null, scale: F.methodScale(shown), note: F.methodScale(shown) === METHOD_SCALE ? S.compressed : "" });
      body = `<div class="treewrap${row ? " has-marks" : ""}"><div class="treelabels" aria-hidden="true"><div style="height:30px"></div>${L.lanes.map((b) => `<div class="treelabel" style="height:${b.y1 - b.y0}px;--lh:${F.laneHue(b.lane.id)}"><span class="lane-dot"></span><span>${esc(F.nm(b.lane))}</span></div>`).join("")}</div>
        <div class="treescroll" tabindex="-1">${svg}</div></div>
        <details class="treehelp"><summary class="mono">${esc(S.how_to_read)}</summary><p>${esc(S.tree_help)}</p></details>`;
    }
    return {
      title: m ? `${F.nm(m)} · ${S.nav_methods}` : S.nav_methods, nav: "methods", keepScroll: !!sel || r.q.toString() !== "",
      focus: m ? "#mp-title" : "",
      html: head + `<p class="count mono">${esc(S.n_methods(G.methods.length))} · ${esc(S.n_lanes(G.lanes.length))}${G.all_methods > G.methods.length ? ` · ${esc(S.n_writing(G.all_methods - G.methods.length))}` : ""}</p>` +
        tools + laneChips + banner + `<div class="methods${m ? " has-panel" : ""}">${m ? panel(m) : ""}<div class="methods__main">${body}</div></div>`,
      after: () => {
        const svg = F.$(".tree");
        if (!svg) return;
        const keep = () => highlight(svg, sel || "");
        svg.addEventListener("mouseover", (e) => { const n = e.target.closest(".node"); if (n) highlight(svg, n.dataset.id); });
        svg.addEventListener("mouseleave", keep);
        svg.addEventListener("focusin", (e) => { const n = e.target.closest(".node"); if (n) highlight(svg, n.dataset.id); });
        svg.addEventListener("focusout", (e) => { if (!svg.contains(e.relatedTarget)) keep(); });
        keep();
        // bring the selected node (or the 1945 line) into view inside the horizontal scroller
        const sc = F.$(".treescroll");
        const target = sel ? F.$(`.node[data-id="${CSS.escape(sel)}"] circle`, svg) : null;
        if (sc && target) sc.scrollLeft = Math.max(0, +target.getAttribute("cx") - sc.clientWidth / 2);
        else if (sc && z > 1) sc.scrollLeft = Math.max(0, +F.$(".tree__1945").getAttribute("x1") - 40);
      },
    };
  };
  F.views.method = F.views.methods;

  /* ---------- qualities and the matrix ---------- */
  function dial(q, i, G, no = i + 1) {
    const S = F.S();
    const col = G.matrix.map((r) => r.scores[i]).filter((x) => x !== null && x !== undefined);
    const cnt = [0, 1, 2, 3].map((k) => col.filter((s) => s === k).length);
    const max = Math.max(1, ...cnt);
    const R = 62, cx = 80, cy = 74;
    const pt = (k) => { const a = Math.PI - (k / 3) * Math.PI; return [cx + R * Math.cos(a), cy - R * Math.sin(a)]; };
    const high = G.matrix.filter((r) => r.scores[i] === 3);
    return `<article class="dial" id="q-${esc(q.id)}">
      <header><span class="dial__no mono">${String(no).padStart(2, "0")}</span><h3 class="dial__name">${esc(F.nm(q))}</h3>${F.nm2(q) ? `<span class="dial__alt">${esc(F.nm2(q))}</span>` : ""}</header>
      ${F.L(q, "ask") ? `<p class="dial__ask">${esc(F.L(q, "ask"))}</p>` : ""}
      <svg class="dial__g" viewBox="0 0 160 92" role="img" aria-label="${esc(S.dial_aria(F.L(q, "low"), F.L(q, "high")))}">
        <path class="dial__arc" d="M${cx - R} ${cy}A${R} ${R} 0 0 1 ${cx + R} ${cy}"/>
        ${col.length ? cnt.map((c, k) => { const [x, y] = pt(k); return `<circle class="dial__dot" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(2 + (7 * c) / max).toFixed(1)}"><title>${esc(S.n_families(c))}</title></circle>`; }).join("") : ""}
      </svg>
      <div class="dial__poles"><span>${esc(F.L(q, "low"))}</span><span>${esc(F.L(q, "high"))}</span></div>
      <p class="dial__def">${esc(F.L(q, "def"))}</p>
      ${F.L(q, "example") ? `<p class="term__ex"><span class="term__lab mono">${esc(S.example)}</span> ${esc(F.L(q, "example"))}</p>` : ""}
      ${high.length ? `<div class="term__rel"><span class="term__lab mono">${esc(S.sits_high)}</span><span class="chips">${high.map((r) => `<a class="chip" href="${F.withQ("#/methods", { hl: r.id })}">${esc(F.nm(r))}</a>`).join("")}</span></div>` : ""}
      ${(q.concepts || []).length ? `<div class="term__rel"><span class="term__lab mono">${esc(S.terms)}</span><span class="chips">${q.concepts.map((id) => F.conceptChip(G.concept[id])).join("")}</span></div>` : ""}
      ${(q.sources || []).length || (q.cite || []).length ? `<details class="dial__src"><summary class="term__lab mono">${esc(S.sources)} ${(q.sources || []).length + (q.cite || []).length}</summary>${(q.sources || []).map((id) => F.workById[id]).filter(Boolean).map(F.workLine).join("")}${(q.cite || []).map((c) => `<p class="dial__cite">${esc(c)}</p>`).join("")}</details>` : ""}
    </article>`;
  }

  /** the methods × qualities matrix; qsel: the selected quality id; base: the page it lives on */
  F.qualityMatrix = (qsel, base = "#/quality") => {
    const S = F.S(), G = F.G;
    const qi = G.qualities.findIndex((q) => q.id === qsel);
    const dot = (s) => (s === null || s === undefined ? "" : `<span class="sdot sdot--${s}" role="img" aria-label="${esc(S.score(s))}"></span>`);
    return G.matrix.length ? `<section class="sec" id="matrix"><div class="sec__head"><h2 class="sec__title">${esc(S.matrix)}</h2></div>
      <p class="sec__lede">${esc(S.matrix_caption)}</p>
      ${qsel ? `<div class="colsel">${dial(G.qualities[qi], qi, G)}<a class="more mono" href="${base}">✕ ${esc(S.clear)}</a></div>` : ""}
      <div class="matrix__scroll" tabindex="0" role="region" aria-label="${esc(S.matrix)}"><table class="matrix">
        <thead><tr><td class="matrix__corner"><span class="mono">${esc(S.matrix_corner)}</span></td>${G.qualities.map((q, i) => `<th scope="col"${i === qi ? ' class="is-col"' : ""}><a href="${F.withQ(base, { q: q.id === qsel ? "" : q.id })}" data-keep="1" title="${esc(F.L(q, "ask"))}"><span>${esc(F.nm(q))}</span></a></th>`).join("")}</tr></thead>
        <tbody>${G.matrix.map((row) => `<tr><th scope="row"><a href="${F.withQ("#/methods", { hl: row.id })}">${esc(F.nm(row))}</a></th>${G.qualities.map((q, i) => `<td${i === qi ? ' class="is-col"' : ""}>${dot(row.scores[i])}</td>`).join("")}</tr>`).join("")}</tbody></table></div>
      <p class="legend-inline mono">${[0, 1, 2, 3].map((s) => `${dot(s)} ${esc(S.score_label[s])}`).join(" &nbsp; ")}</p></section>` : F.section(esc(S.matrix), F.writing(S.matrix));
  };
  F.qualityDial = (q, no, G = F.G) => dial(q, G.qualities.indexOf(q), G, no);
})();
