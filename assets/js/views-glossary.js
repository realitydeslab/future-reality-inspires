/* views-glossary.js: concepts (families, distinction tables first, then the terms), a concept page, a distinction page,
   the models gallery and a model page. */
(() => {
  "use strict";
  const F = window.FRI;
  const { esc, D, TAX } = F;

  /* ---------- a distinction table: sticky row labels, one column per term, the takeaway beneath ---------- */
  F.distTable = (x, { link = true, hl = "" } = {}) => {
    const G = F.G, S = F.S();
    const terms = x.terms.map((t) => G.concept[t]).filter(Boolean);
    const take = F.L(x, "takeaway");
    const src = (x.sources || []).map((s) => (F.workById[s] ? `<a href="#/work/${esc(s)}" data-open="${esc(s)}">${esc(F.workById[s].title)}</a>` : esc(s))).join(" · ");
    return `<figure class="dist" id="x-${esc(x.id)}" style="--cols:${terms.length}">
      <figcaption class="dist__cap"><h3 class="dist__title">${link ? `<a href="#/distinction/${esc(x.id)}">${esc(F.nm(x))}</a>` : esc(F.nm(x))}</h3>
        ${F.L(x, "intro") ? `<p class="dist__intro">${esc(F.L(x, "intro"))}</p>` : ""}</figcaption>
      <div class="dist__scroll" tabindex="0" role="region" aria-label="${esc(F.nm(x))}">
      <table class="dist__t"><thead><tr><td class="dist__corner"></td>${terms.map((c) => `<th scope="col"${c.id === hl ? ' class="is-hl"' : ""}><a href="#/concept/${esc(c.id)}">${esc(F.nm(c))}</a>${F.nm2(c) ? `<small>${esc(F.nm2(c))}</small>` : ""}</th>`).join("")}</tr></thead>
        <tbody>${x.rows.map((r) => `<tr><th scope="row">${esc(F.nm(r))}</th>${r.cells.map((c, i) => `<td${terms[i] && terms[i].id === hl ? ' class="is-hl"' : ""} data-term="${esc(terms[i] ? F.nm(terms[i]) : "")}">${esc(F.nm(c))}</td>`).join("")}</tr>`).join("")}</tbody></table></div>
      ${take ? `<p class="dist__take"><span class="mono">${esc(S.takeaway)}</span> ${esc(take)}</p>` : ""}
      ${src ? `<p class="dist__src mono">${esc(S.sources)}: ${src}</p>` : ""}
    </figure>`;
  };

  /* ---------- one concept, as an entry in a list or at the top of its page ---------- */
  F.conceptEntry = (c, { page = false } = {}) => {
    const G = F.G, S = F.S();
    const who = [c.by, c.year ? F.yr(c.year) : ""].filter(Boolean).join(" · ");
    const aka = F.zh() ? [...(c.aka_zh || []), ...(c.aka || [])] : c.aka || [];
    const vs = (c.vs || []).map((id) => G.concept[id]).filter(Boolean);
    const see = (c.see || []).map((id) => G.concept[id]).filter(Boolean);
    const w = c.source && F.workById[c.source];
    const source = w ? `<div class="term__src"><span class="term__lab mono">${esc(S.source)}</span>${F.workLine(w)}</div>`
      : c.cite ? `<p class="term__src"><span class="term__lab mono">${esc(S.source)}</span> ${esc(c.cite)}${c.url ? ` <a href="${esc(c.url)}" target="_blank" rel="noopener">${esc(S.link)} ↗</a>` : ""}</p>` : "";
    const H = page ? "h1" : "h3";
    return `<article class="term${page ? " term--page" : ""}" id="c-${esc(c.id)}">
      <header class="term__head"><${H} class="term__name"${page ? ' tabindex="-1"' : ""}>${page ? esc(F.nm(c)) : `<a href="#/concept/${esc(c.id)}">${esc(F.nm(c))}</a>`}</${H}>
        ${F.nm2(c) ? `<span class="term__alt">${esc(F.nm2(c))}</span>` : ""}${who ? `<span class="term__by mono">${esc(who)}</span>` : ""}</header>
      <p class="term__def">${esc(F.L(c, "def"))}</p>
      ${aka.length ? `<p class="term__aka"><span class="term__lab mono">${esc(S.aka)}</span> ${esc(aka.join(" · "))}</p>` : ""}
      ${F.L(c, "example") ? `<p class="term__ex"><span class="term__lab mono">${esc(S.example)}</span> ${esc(F.L(c, "example"))}</p>` : ""}
      ${vs.length ? `<div class="term__rel"><span class="term__lab mono">${esc(S.not_confuse)}</span><span class="chips">${vs.map((x) => F.conceptChip(x, "chip--vs")).join("")}</span></div>` : ""}
      ${see.length ? `<div class="term__rel"><span class="term__lab mono">${esc(S.see_also)}</span><span class="chips">${see.map((x) => F.conceptChip(x)).join("")}</span></div>` : ""}
      ${source}
      ${F.L(c, "note") ? `<p class="term__note"><span class="term__lab mono">${esc(S.note)}</span> ${esc(F.L(c, "note"))}</p>` : ""}
    </article>`;
  };

  const famCount = (G, fid) => G.concepts.filter((c) => c.family === fid).length;

  /* ---------- concepts ---------- */
  F.views.concepts = (r) => {
    const S = F.S(), G = F.G;
    const head = F.head(esc(S.nav_concepts), esc(S.concepts_lede));
    if (!G) return { title: S.nav_concepts, html: head + F.loading() };
    if (!G.concepts.length) return { title: S.nav_concepts, html: head + F.writing(S.nav_concepts) };
    const q = (r.q.get("q") || "").trim();
    const fams = TAX.families.filter((f) => famCount(G, f[0]) || G.distinctions.some((x) => G.famOfDist(x) === f[0]));
    const fam = (fams.find((f) => f[0] === r.args[0]) || (!q ? fams[0] : null) || [])[0] || "";
    const famRow = TAX.families.find((f) => f[0] === fam);
    const nav = `<nav class="fams" aria-label="${esc(S.families)}"><ul role="list">${TAX.families.map((f) => { const n = famCount(G, f[0]); const nx = G.distinctions.filter((x) => G.famOfDist(x) === f[0]).length;
      return `<li><a class="fams__a" href="${F.href("concepts", f[0])}"${f[0] === fam && !q ? ' aria-current="page"' : ""}${!n && !nx ? ' aria-disabled="true"' : ""}><span>${esc(F.zh() ? f[2] : f[1])}</span><small class="mono">${n}${nx ? ` · ${nx}▦` : ""}</small></a></li>`; }).join("")}</ul></nav>`;
    let body;
    let title = S.nav_concepts;
    if (q) {
      const nq = F.norm(q);
      const hit = (c) => [c.en, c.zh, ...(c.aka || []), ...(c.aka_zh || [])].some((s) => F.norm(s).includes(nq));
      const hit2 = (c) => !hit(c) && F.norm(F.L(c, "def")).includes(nq);
      const a = G.concepts.filter(hit), b = G.concepts.filter(hit2);
      body = `<p class="count mono" aria-live="polite">${esc(S.n_terms(a.length + b.length))}</p>${a.map((c) => F.conceptEntry(c)).join("")}${b.length ? `<h2 class="sec__title sec__title--s">${esc(S.in_definitions)}</h2>${b.map((c) => F.conceptEntry(c)).join("")}` : ""}${!a.length && !b.length ? `<p class="empty">${esc(S.empty)}</p>` : ""}`;
    } else {
      const xs = G.distinctions.filter((x) => G.famOfDist(x) === fam);
      const cs = G.concepts.filter((c) => c.family === fam);
      title = `${F.zh() ? famRow[2] : famRow[1]} · ${S.nav_concepts}`;
      body = `<header class="famhead"><h2 class="famhead__title">${esc(F.zh() ? famRow[2] : famRow[1])}</h2><p class="vhead__lede">${esc(F.zh() ? famRow[4] : famRow[3])}</p>
          <p class="count mono">${esc([S.n_terms(cs.length), xs.length ? S.n_tables(xs.length) : ""].filter(Boolean).join(" · "))}</p></header>
        ${xs.length ? `<section class="dists"><h2 class="sec__title sec__title--s">${esc(S.distinctions)}</h2>${xs.map((x) => F.distTable(x)).join("")}</section>` : ""}
        <section class="terms"><h2 class="sec__title sec__title--s">${esc(S.terms)}</h2>${cs.length ? `<nav class="az mono" aria-label="${esc(S.terms)}">${cs.map((c) => `<a href="#c-${esc(c.id)}" data-jump="c-${esc(c.id)}">${esc(F.nm(c))}</a>`).join("")}</nav>${cs.map((c) => F.conceptEntry(c)).join("")}` : F.writing(S.terms)}</section>`;
    }
    return {
      title, nav: "concepts", keepScroll: !!q,
      html: head + `<div class="toolbar">${F.search("q", q, S.search_terms)}<span class="count mono">${esc(S.n_terms(G.concepts.length))} · ${esc(S.n_tables(G.distinctions.length))}</span></div>
        <div class="gloss">${nav}<div class="gloss__main">${body}</div></div>`,
    };
  };

  F.views.concept = (r) => {
    const S = F.S(), G = F.G;
    if (!G) return { html: F.loading() };
    const c = G.concept[r.args[0]];
    if (!c) return F.views.notfound();
    const fam = TAX.families.find((f) => f[0] === c.family);
    const xs = G.distOf[c.id] || [];
    const models = G.models.filter((m) => (m.concepts || []).includes(c.id));
    const methods = G.methods.filter((m) => m.concept === c.id);
    const quals = G.qualities.filter((q) => (q.concepts || []).includes(c.id));
    const works = F.sortWorks([...(G.worksOfConcept[c.id] || []), ...(c.source && F.workById[c.source] ? [F.workById[c.source]] : [])].filter((w, i, a) => a.indexOf(w) === i), "old");
    const field = c.field && F.fieldById[c.field];
    return {
      title: F.nm(c), nav: "concepts", list: works,
      html: F.crumbs([[S.nav_concepts, "#/concepts"], [fam ? (F.zh() ? fam[2] : fam[1]) : "", fam ? F.href("concepts", fam[0]) : ""], [F.nm(c), ""]]) +
        `<div class="cpage">${F.conceptEntry(c, { page: true })}
          <aside class="cpage__side">
            ${field ? `<div class="side__b"><h2 class="around__h mono">${esc(S.field)}</h2>${F.fieldChip(field.id)}</div>` : ""}
            ${models.length ? `<div class="side__b"><h2 class="around__h mono">${esc(S.nav_models)}</h2><div class="chips">${models.map(F.modelChip).join("")}</div></div>` : ""}
            ${methods.length ? `<div class="side__b"><h2 class="around__h mono">${esc(S.nav_methods)}</h2><div class="chips">${methods.map(F.methodChip).join("")}</div></div>` : ""}
            ${quals.length ? `<div class="side__b"><h2 class="around__h mono">${esc(S.qualities)}</h2><div class="chips">${quals.map((q) => `<a class="chip" href="#/qualities?q=${esc(q.id)}">${esc(F.nm(q))}</a>`).join("")}</div></div>` : ""}
          </aside></div>
        ${xs.length ? F.section(esc(S.in_tables), xs.map((x) => F.distTable(x, { hl: c.id })).join(""), { n: xs.length }) : ""}
        ${F.section(esc(S.works_term), works.length ? F.grid(works) : "", { n: works.length })}`,
    };
  };

  F.views.distinction = (r) => {
    const S = F.S(), G = F.G;
    if (!G) return { html: F.loading() };
    const x = G.dist[r.args[0]];
    if (!x) return F.views.notfound();
    const fam = TAX.families.find((f) => f[0] === G.famOfDist(x));
    const terms = x.terms.map((t) => G.concept[t]).filter(Boolean);
    return {
      title: F.nm(x), nav: "concepts",
      html: F.crumbs([[S.nav_concepts, "#/concepts"], [fam ? (F.zh() ? fam[2] : fam[1]) : "", fam ? F.href("concepts", fam[0]) : ""], [F.nm(x), ""]]) +
        `<h1 class="vhead__title visually-hidden" tabindex="-1">${esc(F.nm(x))}</h1>` + F.distTable(x, { link: false }) +
        F.section(esc(S.terms), terms.map((c) => F.conceptEntry(c)).join(""), { n: terms.length }),
    };
  };

  /* ---------- models ---------- */
  F.views.models = (r) => {
    const S = F.S(), G = F.G;
    const head = F.head(esc(S.nav_models), esc(S.models_lede));
    if (!G) return { title: S.nav_models, html: head + F.loading() };
    if (!G.models.length) return { title: S.nav_models, html: head + F.writing(S.nav_models) };
    const card = (m, i) => `<a class="mcard${m.id === "futures-cone" ? " mcard--first" : ""}" href="#/model/${esc(m.id)}">
        <span class="mcard__fig">${m.svg ? F.svgFix(m.svg, "g" + i) : `<span class="mcard__none mono">${esc(S.diagram_soon)}</span>`}</span>
        <span class="mcard__body"><span class="mcard__name">${esc(F.nm(m))}</span>${F.nm2(m) ? `<span class="mcard__alt">${esc(F.nm2(m))}</span>` : ""}
        <span class="mcard__by mono">${esc([m.by, F.yr(m.year)].filter(Boolean).join(" · "))}</span></span></a>`;
    // grouped by concept family (data/taxonomy.json families), in taxonomy order; ?f=<family> shows one family
    const fsel = r && r.q ? r.q.get("f") || "" : "";
    const fams = TAX.families.map((f) => ({ id: f[0], en: f[1], zh: f[2], desc_en: f[3], desc_zh: f[4], ms: G.models.filter((m) => (m.family || "") === f[0]) })).filter((f) => f.ms.length);
    const other = G.models.filter((m) => !fams.some((f) => f.id === m.family));
    fams.sort((a, b) => (b.id === "spaces") - (a.id === "spaces"));
    if (other.length) fams.push({ id: "", en: "Other", zh: "其他", ms: other });
    const chips = `<div class="chips chips--wrap">${F.chipLink("#/models", esc(S.all), !fsel, G.models.length)}${fams.filter((f) => f.id).map((f) => F.chipLink(F.withQ("#/models", { f: f.id === fsel ? "" : f.id }), esc(F.nm(f)), f.id === fsel, f.ms.length)).join("")}</div>`;
    let k = 0;
    const body = fams.filter((f) => !fsel || f.id === fsel).map((f) => F.section(esc(F.nm(f)), `${F.L(f, "desc") ? `<p class="sec__lede">${esc(F.L(f, "desc"))}</p>` : ""}<div class="mgrid">${f.ms.map((m) => card(m, k++)).join("")}</div>`, { n: f.ms.length, id: "fam-" + f.id })).join("");
    return { title: S.nav_models, keepScroll: !!fsel, html: head + `<p class="count mono">${esc(S.n_models(G.models.length))}</p>` + chips + body };
  };

  F.views.model = (r) => {
    const S = F.S(), G = F.G;
    if (!G) return { html: F.loading() };
    const m = G.model[r.args[0]];
    if (!m) return F.views.notfound();
    const i = G.models.indexOf(m);
    const prev = G.models[i - 1], next = G.models[i + 1];
    const concepts = (m.concepts || []).map((id) => G.concept[id]).filter(Boolean);
    const methods = G.methods.filter((n) => n.model === m.id);
    const works = (m.sources || []).map((id) => F.workById[id]).filter(Boolean);
    const txt = (k, label) => (F.L(m, k) ? `<section class="mtext"><h2 class="around__h mono">${esc(label)}</h2>${F.L(m, k).split(/\n+/).map((p) => `<p>${esc(p)}</p>`).join("")}</section>` : "");
    return {
      title: F.nm(m), nav: "models", list: works,
      html: F.crumbs([[S.nav_models, "#/models"], [F.nm(m), ""]]) +
        `<header class="vhead"><h1 class="vhead__title" tabindex="-1">${esc(F.nm(m))}</h1>${F.nm2(m) ? `<p class="fhead__alt">${esc(F.nm2(m))}</p>` : ""}
          <p class="count mono">${esc([m.by, F.yr(m.year)].filter(Boolean).join(" · "))}</p></header>
        <div class="mpage">
          <figure class="mpage__fig">${m.svg ? F.svgFix(m.svg, "p") : `<div class="mcard__none mono">${esc(S.diagram_soon)}</div>`}</figure>
          <div class="mpage__text">
            <p class="mpage__sum">${esc(F.L(m, "summary"))}</p>
            ${(m.parts || []).length ? `<section class="mtext"><h2 class="around__h mono">${esc(S.parts)}</h2><ol class="legend">${m.parts.map((p) => `<li><b>${esc(F.nm(p))}</b>${F.nm2(p) ? ` <small>${esc(F.nm2(p))}</small>` : ""}<span>${esc(F.L(p, "desc"))}</span></li>`).join("")}</ol></section>` : ""}
            ${txt("read", S.how_to_read)}${txt("limits", S.criticised)}${txt("lineage", S.lineage)}
            ${m.cite ? `<section class="mtext"><h2 class="around__h mono">${esc(S.reference)}</h2><p>${esc(m.cite)}${m.url ? ` <a href="${esc(m.url)}" target="_blank" rel="noopener">${esc(S.link)} ↗</a>` : ""}</p></section>` : ""}
            ${concepts.length ? `<section class="mtext"><h2 class="around__h mono">${esc(S.terms)}</h2><div class="chips">${concepts.map((c) => F.conceptChip(c)).join("")}</div></section>` : ""}
            ${methods.length ? `<section class="mtext"><h2 class="around__h mono">${esc(S.nav_methods)}</h2><div class="chips">${methods.map(F.methodChip).join("")}</div></section>` : ""}
          </div></div>
        ${F.section(esc(S.sources_on_site), works.length ? F.grid(works) : "", { n: works.length })}
        <nav class="pager mono">${prev ? `<a href="#/model/${esc(prev.id)}">← ${esc(F.nm(prev))}</a>` : "<span></span>"}${next ? `<a href="#/model/${esc(next.id)}">${esc(F.nm(next))} →</a>` : ""}</nav>`,
    };
  };
})();
