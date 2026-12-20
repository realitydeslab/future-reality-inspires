/* views-works.js: field pages (part › field › sub-field), all works with search and facets, papers. */
(() => {
  "use strict";
  const F = window.FRI;
  const { esc, D, TAX } = F;

  /* ---------- filter state (in the hash query) ---------- */
  const list = (q, k) => (q.get(k) || "").split(",").filter(Boolean);
  F.readFilters = (q) => ({ q: q.get("q") || "", part: q.get("part") || "", f: q.get("f") || "", s: q.get("s") || "", k: list(q, "k"), l: list(q, "l"), m: list(q, "m"),
    era: q.get("era") || "", col: list(q, "col"), v: q.get("v") === "1", p: q.get("p") === "1", sort: q.get("sort") || "new" });
  F.filterQuery = (st) => ({ q: st.q, part: st.part, f: st.f, s: st.s, k: st.k, l: st.l, m: st.m, era: st.era, col: st.col, v: st.v, p: st.p, sort: st.sort === "new" ? "" : st.sort });
  const inF = (w, f) => w.field === f || (w.also || []).includes(f);
  F.match = (w, st, skip = "") => {
    if (st.v && !(w.video && w.video.url)) return false;
    if (st.p && !(w.paper && w.paper.url)) return false;
    if (skip !== "tree") {
      if (st.part && !(F.partOf[w.field] === st.part || (w.also || []).some((a) => F.partOf[a] === st.part))) return false;
      if (st.f && !inF(w, st.f)) return false;
      if (st.s && !(w.field === st.f && w.sub === st.s)) return false;
    }
    if (skip !== "k" && st.k.length && !st.k.includes(w.kind)) return false;
    if (skip !== "l" && st.l.length && !(w.lenses || []).some((x) => st.l.includes(x))) return false;
    if (skip !== "m" && st.m.length && !(w.modes || []).some((x) => st.m.includes(x))) return false;
    if (skip !== "col" && st.col.length && !(w.collections || []).some((x) => st.col.includes(x))) return false;
    if (skip !== "era" && st.era) { const e = F.eraById[st.era]; if (!e || typeof w.year !== "number" || w.year < e.from || w.year > e.to) return false; }
    if (st.q && !F.hay(w).includes(F.norm(st.q))) return false;
    return true;
  };

  /* ---------- works ---------- */
  F.views.works = (r) => {
    const S = F.S();
    const st = F.readFilters(r.q);
    const shown = F.sortWorks(D.works.filter((w) => F.match(w, st)), st.sort);
    const base = (skip) => D.works.filter((w) => F.match(w, st, skip));
    const link = (patch) => F.withQ("#/works", F.filterQuery({ ...st, ...patch }));
    const toggle = (arr, v) => (arr.includes(v) ? arr.filter((x) => x !== v) : [...arr, v]);
    // part › field › sub-field, single choice at each level
    const tb = base("tree");
    const cntPart = {}, cntField = {}, cntSub = {};
    tb.forEach((w) => { const fs = [w.field, ...(w.also || [])]; new Set(fs.map((f) => F.partOf[f])).forEach((p) => { cntPart[p] = (cntPart[p] || 0) + 1; }); fs.forEach((f) => { cntField[f] = (cntField[f] || 0) + 1; }); cntSub[w.field + "/" + w.sub] = (cntSub[w.field + "/" + w.sub] || 0) + 1; });
    const tree = `<ul class="ftree" role="list">${TAX.field_groups.map((g) => {
      const onP = st.part === g.id || g.fields.includes(st.f);
      return `<li style="--h:var(--p-${esc(g.id)})"><a class="ftree__part" href="${link({ part: onP && !st.f ? "" : g.id, f: "", s: "" })}"${onP && !st.f ? ' aria-current="true"' : ""}><span class="card__dot"></span>${esc(F.nm(g))}<small>${cntPart[g.id] || 0}</small></a>
        ${onP ? `<ul role="list">${g.fields.map((fid) => { const f = F.fieldById[fid]; const onF = st.f === fid;
          return `<li><a class="ftree__field" href="${link({ part: g.id, f: onF && !st.s ? "" : fid, s: "" })}"${onF && !st.s ? ' aria-current="true"' : ""}>${esc(F.nm(f))}<small>${cntField[fid] || 0}</small></a>
            ${onF ? `<ul role="list">${f.subs.map((s) => `<li><a class="ftree__sub" href="${link({ part: g.id, f: fid, s: st.s === s.id ? "" : s.id })}"${st.s === s.id ? ' aria-current="true"' : ""}>${esc(F.nm(s))}<small>${cntSub[fid + "/" + s.id] || 0}</small></a></li>`).join("")}</ul>` : ""}</li>`; }).join("")}</ul>` : ""}</li>`;
    }).join("")}</ul>`;
    const facet = (label, key, items, test) => {
      const b = base(key);
      const rows = items.map(([v, text]) => { const n = b.filter((w) => test(w, v)).length; const on = Array.isArray(st[key]) ? st[key].includes(v) : st[key] === v;
        return n || on ? `<a class="chip" href="${link({ [key]: Array.isArray(st[key]) ? toggle(st[key], v) : on ? "" : v })}"${on ? ' aria-current="true"' : ""}>${esc(text)}<small>${n}</small></a>` : ""; }).join("");
      return rows ? `<div class="facet"><h3 class="facet__label mono">${esc(label)}</h3><div class="chips">${rows}</div></div>` : "";
    };
    const nf = [st.part, st.f, st.era, st.v, st.p].filter(Boolean).length + st.k.length + st.l.length + st.m.length + st.col.length;
    const facets = `${facet(S.f_kind, "k", TAX.kinds.map((x) => [x[0], F.zh() ? x[2] : x[1]]), (w, v) => w.kind === v)}
      ${facet(S.f_era, "era", TAX.eras.map((e) => [e.id, `${F.nm(e)} · ${F.eraLabel(e)}`]), (w, v) => { const e = F.eraById[v]; return typeof w.year === "number" && w.year >= e.from && w.year <= e.to; })}
      ${facet(S.f_lens, "l", TAX.lenses.map((x) => [x[0], F.zh() ? x[2] : x[1]]), (w, v) => (w.lenses || []).includes(v))}
      ${facet(S.f_mode, "m", TAX.modes.map((x) => [x[0], F.zh() ? x[2] : x[1]]), (w, v) => (w.modes || []).includes(v))}
      ${facet(S.f_list, "col", TAX.collections.map((c) => [c.id, F.nm(c)]), (w, v) => (w.collections || []).includes(v))}
      <div class="facet"><h3 class="facet__label mono">${esc(S.f_media)}</h3><div class="chips">
        <a class="chip" href="${link({ v: !st.v })}"${st.v ? ' aria-current="true"' : ""}>▶ ${esc(S.has_video)}<small>${base("").filter((w) => w.video && w.video.url).length}</small></a>
        <a class="chip" href="${link({ p: !st.p })}"${st.p ? ' aria-current="true"' : ""}>¶ ${esc(S.has_paper)}<small>${base("").filter((w) => w.paper && w.paper.url).length}</small></a></div></div>`;
    const crumb = st.f ? F.crumbs([[S.nav_works, "#/works"], [F.nm(F.part(st.f)), link({ part: F.partOf[st.f], f: "", s: "" })], [F.nm(F.fieldById[st.f]), st.s ? link({ s: "" }) : ""], ...(st.s ? [[F.nm(F.subById[st.f + "/" + st.s]), ""]] : [])])
      : st.part ? F.crumbs([[S.nav_works, "#/works"], [F.nm(F.partById[st.part]), ""]]) : "";
    return {
      title: S.nav_works, list: shown, keepScroll: true,
      html: `<div class="works">
        <aside class="works__side"><details class="filters" ${innerWidth > 960 ? "open" : ""}><summary class="filters__sum mono">${esc(S.filters)}${nf ? ` · ${nf}` : ""}</summary>
          <div class="facet"><h3 class="facet__label mono">${esc(S.f_where)}</h3>${tree}</div>${facets}
          ${nf || st.q ? `<a class="btn btn--quiet mono clearall" href="#/works">${esc(S.clear)}</a>` : ""}</details></aside>
        <div class="works__main">
          ${F.head(esc(S.nav_works), "", crumb)}
          <div class="toolbar">${F.search("q", st.q, S.search_works)}
            <label class="sel"><span class="visually-hidden">${esc(S.sort)}</span><select data-q="sort">${[["new", S.sort_new], ["old", S.sort_old], ["title", S.sort_title]].map(([k, t]) => `<option value="${k}"${st.sort === k ? " selected" : ""}>${esc(t)}</option>`).join("")}</select></label></div>
          <p class="count mono" aria-live="polite">${esc(S.n_works(shown.length))}</p>
          ${shown.length ? `<div class="grid" id="worksGrid"></div>` : `<p class="empty">${esc(S.empty)}</p>`}
        </div></div>`,
      after: () => F.fill(F.$("#worksGrid"), shown, F.card, 24, 36),
    };
  };

  /* ---------- papers ---------- */
  F.views.papers = (r) => {
    const S = F.S();
    const st = F.readFilters(r.q);
    const rows = F.sortWorks(D.works.filter((w) => w.paper && w.paper.url && F.match(w, st)), st.sort);
    const counts = {}; D.works.forEach((w) => { if (w.paper && w.paper.url) counts[w.field] = (counts[w.field] || 0) + 1; });
    const row = (w) => `<tr><td class="mono">${esc(F.yr(w.year))}</td>
      <td><a class="papers__title" href="#/work/${esc(w.id)}" data-open="${esc(w.id)}">${esc(w.title)}</a><div class="papers__who">${esc(w.authors || "")}</div></td>
      <td class="papers__venue"><a href="${esc(w.paper.url)}" target="_blank" rel="noopener">${esc(w.paper.venue || S.link)} ↗</a>${w.status === "preprint" ? ` <span class="tag">${esc(F.pair(TAX.status, "preprint"))}</span>` : ""}</td>
      <td>${F.fieldChip(w.field, w.sub)}</td></tr>`;
    return {
      title: S.nav_papers, list: rows, keepScroll: true,
      html: F.head(esc(S.nav_papers), esc(S.papers_lede)) +
        `<div class="toolbar">${F.search("q", st.q, S.search_works)}${F.fieldSelect("f", st.f, S.field, counts)}</div>
        <p class="count mono" aria-live="polite">${esc(S.papers_n(rows.length))}</p>
        ${rows.length ? `<table class="papers"><thead><tr><th scope="col">${esc(S.col_year)}</th><th scope="col">${esc(S.col_title)}</th><th scope="col">${esc(S.col_venue)}</th><th scope="col">${esc(S.col_field)}</th></tr></thead><tbody id="paperRows"></tbody></table>` : `<p class="empty">${esc(S.empty)}</p>`}`,
      after: () => F.fill(F.$("#paperRows"), rows, row, 60, 80),
    };
  };

  /* ---------- field page ---------- */
  F.views.field = (r) => {
    const S = F.S();
    const f = F.fieldById[r.args[0]];
    if (!f) return F.views.notfound();
    const part = F.part(f.id);
    const subId = f.subs.some((s) => s.id === r.args[1]) ? r.args[1] : "";
    const own = F.sortWorks(F.worksOfField[f.id] || []);
    const also = F.sortWorks(D.works.filter((w) => w.field !== f.id && (w.also || []).includes(f.id)));
    const ofSub = (sid) => own.filter((w) => w.sub === sid);
    const hist = F.L(D.meta[f.id] || {}, "history");
    const people = D.people.filter((p) => (p.fields || []).includes(f.id)).sort((a, b) => (b.n_works || 0) - (a.n_works || 0));
    const groups = D.orgs.filter((o) => (o.fields || []).includes(f.id)).sort((a, b) => (b.n_works || 0) - (a.n_works || 0));
    const events = D.events.filter((e) => (e.fields || []).includes(f.id)).sort((a, b) => a.year - b.year);
    const G = F.G;
    const terms = G ? uniq([...G.concepts.filter((c) => c.field === f.id), ...[...own, ...also].map((w) => w.cid && G.concept[w.cid]).filter(Boolean)]) : null;
    const subnav = `<nav class="subnav" aria-label="${esc(S.subfields)}"><a class="subnav__a" href="${F.href("field", f.id)}"${!subId ? ' aria-current="page"' : ""}>${esc(S.all)}<small>${own.length + also.length}</small></a>${f.subs.map((s) => `<a class="subnav__a" href="${F.href("field", f.id, s.id)}"${subId === s.id ? ' aria-current="page"' : ""}>${esc(F.nm(s))}<small>${ofSub(s.id).length}</small></a>`).join("")}${also.length ? `<a class="subnav__a subnav__a--also" href="${F.href("field", f.id, "_also")}"${r.args[1] === "_also" ? ' aria-current="page"' : ""}>${esc(S.also_title)}<small>${also.length}</small></a>` : ""}</nav>`;
    const secs = [];
    let listAll = [];
    const onlyAlso = r.args[1] === "_also";
    const LIMIT = 8;
    const subSec = (s) => {
      const ws = ofSub(s.id);
      listAll = listAll.concat(ws);
      const full = !!subId;
      return `<section class="sec sub" id="sub-${esc(s.id)}"><div class="sec__head"><h2 class="sec__title">${esc(F.nm(s))}</h2><span class="sec__n mono">${ws.length}</span>
        ${!full && ws.length > LIMIT ? `<span class="sec__more"><a class="more mono" href="${F.href("field", f.id, s.id)}">${esc(S.all_n(ws.length))}</a></span>` : ""}</div>
        <p class="sec__lede">${esc(F.L(s, "desc"))}</p>
        ${ws.length ? `<div class="grid" data-sub-grid="${esc(s.id)}"></div>` : `<p class="muted">${esc(S.no_works_yet)}</p>`}</section>`;
    };
    if (onlyAlso) { listAll = also; secs.push(`<section class="sec"><div class="sec__head"><h2 class="sec__title">${esc(S.also_title)}</h2><span class="sec__n mono">${also.length}</span></div><p class="sec__lede">${esc(S.also_desc)}</p><div class="grid" data-sub-grid="_also"></div></section>`); }
    else (subId ? f.subs.filter((s) => s.id === subId) : f.subs).forEach((s) => secs.push(subSec(s)));
    if (!subId && !onlyAlso && also.length) { secs.push(`<section class="sec"><div class="sec__head"><h2 class="sec__title">${esc(S.also_title)}</h2><span class="sec__n mono">${also.length}</span>${also.length > LIMIT ? `<span class="sec__more"><a class="more mono" href="${F.href("field", f.id, "_also")}">${esc(S.all_n(also.length))}</a></span>` : ""}</div><p class="sec__lede">${esc(S.also_desc)}</p><div class="grid" data-sub-grid="_also"></div></section>`); listAll = listAll.concat(also.slice(0, LIMIT)); }
    const around = !subId && !onlyAlso ? `<div class="around">
      ${people.length ? `<section class="around__b"><h2 class="around__h mono">${esc(S.nav_people)} <small>${people.length}</small></h2><div class="chips">${people.slice(0, 18).map(F.personChip).join("")}</div>${people.length > 18 ? `<a class="more mono" href="${F.withQ("#/people", { f: f.id })}">${esc(S.all_n(people.length))}</a>` : ""}</section>` : ""}
      ${groups.length ? `<section class="around__b"><h2 class="around__h mono">${esc(S.nav_groups)} <small>${groups.length}</small></h2><div class="chips">${groups.slice(0, 14).map(F.groupChip).join("")}</div>${groups.length > 14 ? `<a class="more mono" href="${F.withQ("#/groups", { f: f.id })}">${esc(S.all_n(groups.length))}</a>` : ""}</section>` : ""}
      ${events.length ? `<section class="around__b"><h2 class="around__h mono">${esc(S.milestones)} <small>${events.length}</small></h2><ol class="mlist">${events.slice(0, 10).map(F.milestoneLine).join("")}</ol>${events.length > 10 ? `<a class="more mono" href="${F.withQ("#/history", { f: f.id })}">${esc(S.all_n(events.length))}</a>` : ""}</section>` : ""}
      <section class="around__b"><h2 class="around__h mono">${esc(S.terms)} ${terms ? `<small>${terms.length}</small>` : ""}</h2>${!terms ? F.loading() : terms.length ? `<div class="chips">${terms.slice(0, 24).map((c) => F.conceptChip(c)).join("")}</div>` : `<p class="muted">${esc(S.soon)}</p>`}</section>
    </div>` : "";
    return {
      title: F.nm(f), list: listAll, nav: "fields",
      html: `<div class="field" style="--h:${F.hue(f.id)}">
        ${F.crumbs([[F.nm(part), F.withQ("#/works", { part: part && part.id })], [F.nm(f), subId || onlyAlso ? F.href("field", f.id) : ""], ...(subId ? [[F.nm(F.subById[f.id + "/" + subId]), ""]] : onlyAlso ? [[S.also_title, ""]] : [])])}
        <header class="fhead"><div class="fhead__main"><span class="fhead__no mono">${String(F.fieldNo[f.id]).padStart(2, "0")}</span>
          <h1 class="vhead__title fhead__title" tabindex="-1">${esc(F.nm(f))}</h1>${F.nm2(f) ? `<p class="fhead__alt">${esc(F.nm2(f))}</p>` : ""}
          <p class="vhead__lede">${esc(F.L(f, "desc"))}</p>
          <p class="count mono">${esc([S.n_works(own.length), also.length ? S.n_also(also.length) : "", S.n_subs(f.subs.length), people.length ? S.n_people(people.length) : "", groups.length ? S.n_groups(groups.length) : "", events.length ? S.n_milestones(events.length) : ""].filter(Boolean).join(" · "))}</p></div>
          ${hist && !subId && !onlyAlso ? `<div class="fhist"><h2 class="fhist__h mono">${esc(S.field_history)}</h2>${hist.split(/\n+/).map((p) => `<p>${esc(p)}</p>`).join("")}</div>` : ""}
        </header>
        ${subnav}
        ${subId ? `<p class="sec__lede">${esc(F.L(F.subById[f.id + "/" + subId], "desc"))}</p>` : ""}
        ${secs.join("")}
        ${around}
      </div>`,
      after: () => {
        if (onlyAlso) F.fill(F.$('[data-sub-grid="_also"]'), also, F.card, 24, 36);
        else {
          (subId ? f.subs.filter((s) => s.id === subId) : f.subs).forEach((s) => { const ws = ofSub(s.id); const el = F.$(`[data-sub-grid="${s.id}"]`); if (!el) return; subId ? F.fill(el, ws, F.card, 24, 36) : (el.innerHTML = ws.slice(0, LIMIT).map(F.card).join("")); });
          const a = F.$('[data-sub-grid="_also"]'); if (a) a.innerHTML = also.slice(0, LIMIT).map(F.card).join("");
        }
      },
    };
  };
  const uniq = (arr) => [...new Map(arr.map((x) => [x.id, x])).values()];

  /* a milestone as a line: year, title, one line; opens the linked work */
  F.milestoneLine = (e) => {
    const t = F.L(e, "text");
    const title = F.nm(e);
    const inner = `<span class="mline__year mono">${esc(F.yr(e.year))}</span><span class="mline__body"><span class="mline__title">${esc(title)}</span>${t ? `<span class="mline__text">${esc(t)}</span>` : ""}</span>`;
    return `<li class="mline">${e.work && F.workById[e.work] ? `<a href="#/work/${esc(e.work)}" data-open="${esc(e.work)}">${inner}</a>` : e.url ? `<a href="${esc(e.url)}" target="_blank" rel="noopener">${inner}</a>` : `<span class="mline__plain">${inner}</span>`}</li>`;
  };
})();
