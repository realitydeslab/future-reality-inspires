/* views-history.js: the eight eras as a band; an era's text, milestones, classic works and people; a year-by-year list. */
(() => {
  "use strict";
  const F = window.FRI;
  const { esc, D, TAX } = F;

  const inEra = (e) => (y) => typeof y === "number" && y >= e.from && y <= e.to;

  F.views.history = (r) => {
    const S = F.S();
    const era = F.eraById[r.args[0]] || null;
    const part = r.q.get("part") || "";
    const fsel = r.q.get("f") || "";
    const years = r.q.get("list") === "years";
    const okF = (fields) => (!fsel || fields.includes(fsel)) && (!part || fields.some((f) => F.partOf[f] === part));
    const okW = (w) => okF([w.field, ...(w.also || [])]);
    const okE = (e) => (!fsel && !part) || okF(e.fields || []);
    const q = (patch) => F.withQ(era ? F.href("history", era.id) : "#/history", { part, f: fsel, list: years ? "years" : "", ...patch });
    const band = `<nav class="eras" aria-label="${esc(S.eras)}">${TAX.eras.map((e, i) => {
      const n = D.events.filter((x) => x.era === e.id && okE(x)).length;
      return `<a class="era" href="${F.withQ(F.href("history", e.id), { part, f: fsel, list: years ? "years" : "" })}"${era && era.id === e.id ? ' aria-current="page"' : ""}>
        <span class="era__no mono">${i + 1}</span><span class="era__name">${esc(F.nm(e))}</span><span class="era__years mono">${esc(F.eraLabel(e))}</span>${n ? `<span class="era__n mono">${esc(S.n_milestones(n))}</span>` : ""}</a>`;
    }).join("")}</nav>`;
    const partChips = `<div class="chips">${F.chipLink(q({ part: "", f: "" }), esc(S.all), !part && !fsel)}${TAX.field_groups.map((g) => F.chipLink(q({ part: part === g.id ? "" : g.id, f: "" }), `<span class="card__dot" style="--h:var(--p-${esc(g.id)})"></span>${esc(F.nm(g))}`, part === g.id && !fsel)).join("")}</div>`;
    const toolbar = `<div class="toolbar">${partChips}${F.fieldSelect("f", fsel, S.field)}
      <div class="seg" role="group" aria-label="${esc(S.display)}"><a class="seg__a" href="${q({ list: "" })}"${!years ? ' aria-current="true"' : ""}>${esc(S.by_era)}</a><a class="seg__a" href="${q({ list: "years" })}"${years ? ' aria-current="true"' : ""}>${esc(S.year_by_year)}</a></div></div>`;

    if (years) {
      const ws = D.works.filter((w) => typeof w.year === "number" && okW(w) && (!era || inEra(era)(w.year))).sort((a, b) => a.year - b.year || a.title.localeCompare(b.title));
      const dec = (y) => (y < 1800 ? Math.floor(y / 100) * 100 : Math.floor(y / 10) * 10);
      const decs = [...new Set(ws.map((w) => dec(w.year)))];
      const lab = (d) => (d < 0 ? F.yr(d) : d < 1800 ? S.century(d) : S.decade(d));
      return {
        title: S.nav_history, list: ws, keepScroll: true,
        html: F.head(esc(S.nav_history), esc(S.history_lede)) + band + toolbar +
          `<p class="count mono">${esc(S.n_works(ws.length))}</p>
          <nav class="jump mono" aria-label="${esc(S.jump)}">${decs.map((d) => `<a href="#dec-${d}" data-jump="dec-${d}">${esc(lab(d))}</a>`).join("")}</nav>
          ${decs.map((d) => `<section class="decade" id="dec-${d}"><h2 class="decade__h mono">${esc(lab(d))}</h2><div class="decade__items" data-dec="${d}"></div></section>`).join("")}`,
        after: () => decs.forEach((d) => F.fill(F.$(`[data-dec="${d}"]`), ws.filter((w) => dec(w.year) === d), F.workLine, 30, 60)),
      };
    }

    if (!era) {
      const rows = TAX.eras.map((e, i) => {
        const ev = D.events.filter((x) => x.era === e.id && okE(x));
        const nw = D.works.filter((w) => inEra(e)(w.year) && okW(w)).length;
        const txt = F.L(D.eras[e.id] || {}, "text");
        return `<a class="erarow" href="${F.withQ(F.href("history", e.id), { part, f: fsel })}">
          <span class="erarow__no mono">${i + 1}</span>
          <span class="erarow__head"><span class="erarow__name">${esc(F.nm(e))}</span><span class="erarow__years mono">${esc(F.eraLabel(e))}</span></span>
          <span class="erarow__text">${esc(F.firstSentences(txt, 2) || S.soon)}</span>
          <span class="erarow__n mono">${esc([S.n_milestones(ev.length), S.n_works(nw)].join(" · "))}</span></a>`;
      }).join("");
      return { title: S.nav_history, html: F.head(esc(S.nav_history), esc(S.history_lede)) + band + toolbar + `<div class="erarows">${rows}</div>` };
    }

    const txt = F.L(D.eras[era.id] || {}, "text");
    const ev = D.events.filter((x) => x.era === era.id && okE(x)).sort((a, b) => a.year - b.year || (a.date || "").localeCompare(b.date || ""));
    const ws = D.works.filter((w) => inEra(era)(w.year) && okW(w));
    let classics = ws.filter((w) => (w.collections || []).includes("classic"));
    if (classics.length < 6) classics = classics.concat(ws.filter((w) => !classics.includes(w) && ((w.collections || []).includes("start") || w.featured)));
    if (classics.length < 6) classics = classics.concat(ws.filter((w) => !classics.includes(w)).sort((a, b) => F.looks(b) - F.looks(a)).slice(0, 8 - classics.length));
    classics.sort((a, b) => a.year - b.year);
    const pc = {};
    ws.forEach((w) => (w.people || []).forEach((p) => { pc[p] = (pc[p] || 0) + 1; }));
    const people = Object.keys(pc).map((id) => F.peopleById[id]).filter(Boolean).sort((a, b) => pc[b.id] - pc[a.id]);
    const i = TAX.eras.indexOf(era);
    const prev = TAX.eras[i - 1], next = TAX.eras[i + 1];
    return {
      title: `${F.nm(era)} · ${S.nav_history}`, list: classics, keepScroll: false,
      html: F.crumbs([[S.nav_history, F.withQ("#/history", { part, f: fsel })], [F.nm(era), ""]]) + band + toolbar +
        `<div class="eraview">
          <header class="eraview__head"><span class="mono eraview__years">${esc(F.eraLabel(era))}</span><h1 class="vhead__title" tabindex="-1">${esc(F.nm(era))}</h1>${F.nm2(era) ? `<p class="fhead__alt">${esc(F.nm2(era))}</p>` : ""}
            ${txt ? txt.split(/\n+/).map((p) => `<p class="eraview__text">${esc(p)}</p>`).join("") : `<p class="muted">${esc(S.soon)}</p>`}
            <p class="count mono">${esc([S.n_milestones(ev.length), S.n_works(ws.length), people.length ? S.n_people(people.length) : ""].filter(Boolean).join(" · "))}</p>
            <a class="more mono" href="${F.withQ("#/works", { era: era.id, part, f: fsel })}">${esc(S.works_of_era(ws.length))}</a></header>
          <section class="eraview__ms"><h2 class="around__h mono">${esc(S.milestones)}</h2>${ev.length ? `<ol class="mlist mlist--big">${ev.map(F.milestoneLine).join("")}</ol>` : `<p class="muted">${esc(S.no_milestones)}</p>`}</section>
        </div>
        ${F.section(esc(S.classics_of_era), classics.length ? F.strip(classics) : "", { n: classics.length })}
        ${F.section(esc(S.people_of_era), people.length ? `<div class="chips">${people.slice(0, 40).map(F.personChip).join("")}</div>` : "", { n: people.length })}
        <nav class="pager mono">${prev ? `<a href="${F.withQ(F.href("history", prev.id), { part, f: fsel })}">← ${esc(F.nm(prev))}</a>` : "<span></span>"}${next ? `<a href="${F.withQ(F.href("history", next.id), { part, f: fsel })}">${esc(F.nm(next))} →</a>` : ""}</nav>`,
    };
  };
})();
