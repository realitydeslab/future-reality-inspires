/* views-people.js: people (grid, search, role and field filters), a person page; groups (typographic tiles), a group page. */
(() => {
  "use strict";
  const F = window.FRI;
  const { esc, D, TAX } = F;

  const worksOf = (pid) => F.sortWorks(D.works.filter((w) => (w.people || []).includes(pid)), "old");

  F.views.people = (r) => {
    const S = F.S();
    const q = F.norm(r.q.get("q") || ""), role = r.q.get("role") || "", fsel = r.q.get("f") || "";
    const ok = (p, skip) => (skip === "role" || !role || (p.roles || []).includes(role)) && (skip === "f" || !fsel || (p.fields || []).includes(fsel)) &&
      (!q || F.norm([p.name, p.zh, p.country, p.description, p.description_zh].join(" ")).includes(q));
    const shown = D.people.filter((p) => ok(p));
    const rc = {}; D.people.filter((p) => ok(p, "role")).forEach((p) => (p.roles || []).forEach((x) => { rc[x] = (rc[x] || 0) + 1; }));
    const fc = {}; D.people.filter((p) => ok(p, "f")).forEach((p) => (p.fields || []).forEach((x) => { fc[x] = (fc[x] || 0) + 1; }));
    const link = (patch) => F.withQ("#/people", { q: r.q.get("q") || "", role, f: fsel, ...patch });
    return {
      title: S.nav_people, keepScroll: true,
      html: F.head(esc(S.nav_people), esc(S.people_lede)) +
        `<div class="toolbar">${F.search("q", r.q.get("q"), S.search_people)}${F.fieldSelect("f", fsel, S.field, fc)}</div>
        <div class="chips chips--wrap">${F.chipLink(link({ role: "" }), esc(S.all), !role)}${TAX.roles.map(([k, en, zh]) => (rc[k] || role === k ? F.chipLink(link({ role: role === k ? "" : k }), esc(F.zh() ? zh : en), role === k, rc[k] || 0) : "")).join("")}</div>
        <p class="count mono" aria-live="polite">${esc(S.n_people(shown.length))}</p>
        ${shown.length ? `<div class="pgrid" id="pgrid"></div>` : D.people.length ? `<p class="empty">${esc(S.empty)}</p>` : F.writing(S.nav_people)}`,
      after: () => F.fill(F.$("#pgrid"), shown, F.personCard, 48, 60),
    };
  };

  F.views.person = (r) => {
    const S = F.S();
    const p = F.peopleById[r.args[0]];
    if (!p) return F.views.notfound();
    const works = worksOf(p.id);
    const groups = D.orgs.filter((o) => (o.people_ids || []).includes(p.id));
    const desc = F.L(p, "description");
    const G = F.G;
    const concepts = G ? G.concepts.filter((c) => c.by && (c.by.includes(p.name) || (p.zh && c.by.includes(p.zh)))) : [];
    const portrait = p.image && p.image.src
      ? `<figure class="portrait"><img src="${esc(p.image.src)}" alt="${esc(p.name)}" width="${p.image.w || ""}" height="${p.image.h || ""}">${p.image.credit || p.image.licence ? `<figcaption class="credit mono">${esc([p.image.credit, p.image.licence].filter(Boolean).join(" · "))}${p.image.source ? ` · <a href="${esc(p.image.source)}" target="_blank" rel="noopener">${esc(S.image_source)}</a>` : ""}</figcaption>` : ""}</figure>`
      : `<div class="portrait portrait--ini" style="--h:${F.hue((p.fields || [])[0])}" aria-hidden="true"><span>${esc(F.initials(p.name))}</span></div>`;
    return {
      title: F.personName(p), nav: "people", list: works,
      html: F.crumbs([[S.nav_people, "#/people"], [F.personName(p), ""]]) +
        `<div class="ppage">${portrait}<div class="ppage__body">
          <h1 class="vhead__title" tabindex="-1">${esc(F.personName(p))}</h1>${F.zh() && p.zh && p.zh !== p.name ? `<p class="fhead__alt">${esc(p.name)}</p>` : !F.zh() && p.zh ? `<p class="fhead__alt">${esc(p.zh)}</p>` : ""}
          <p class="count mono">${esc([F.years(p.born, p.died), p.country].filter(Boolean).join(" · "))}</p>
          ${(p.roles || []).length ? `<p class="ppage__roles">${esc(p.roles.map(F.roleSingular).join(" · "))}</p>` : ""}
          ${desc ? `<p class="ppage__desc">${esc(desc)}</p>` : F.details ? "" : F.loading()}
          ${(p.fields || []).length ? `<div class="chips">${p.fields.map((f) => F.fieldChip(f)).join("")}</div>` : ""}
          ${groups.length ? `<div class="term__rel"><span class="term__lab mono">${esc(S.nav_groups)}</span><span class="chips">${groups.map(F.groupChip).join("")}</span></div>` : ""}
          ${concepts.length ? `<div class="term__rel"><span class="term__lab mono">${esc(S.terms_by)}</span><span class="chips">${concepts.map((c) => F.conceptChip(c)).join("")}</span></div>` : ""}
          <p class="links">${[p.url ? `<a href="${esc(p.url)}" target="_blank" rel="noopener">${esc(S.website)} ↗</a>` : "", p.wiki ? `<a href="${esc(p.wiki)}" target="_blank" rel="noopener">Wikipedia ↗</a>` : ""].filter(Boolean).join("")}</p>
        </div></div>
        ${F.section(esc(S.works_on_site), works.length ? F.grid(works) : `<p class="muted">${esc(S.no_works_yet)}</p>`, { n: works.length })}`,
    };
  };

  F.views.groups = (r) => {
    const S = F.S();
    const q = F.norm(r.q.get("q") || ""), type = r.q.get("type") || "", fsel = r.q.get("f") || "";
    const ok = (o, skip) => (skip === "type" || !type || o.type === type) && (skip === "f" || !fsel || (o.fields || []).includes(fsel)) &&
      (!q || F.norm([o.name, o.based, o.based_zh, o.description, o.description_zh, ...(o.people || []), ...(o.known_for || [])].join(" ")).includes(q));
    const shown = D.orgs.filter((o) => ok(o));
    const tc = {}; D.orgs.filter((o) => ok(o, "type")).forEach((o) => { tc[o.type] = (tc[o.type] || 0) + 1; });
    const fc = {}; D.orgs.filter((o) => ok(o, "f")).forEach((o) => (o.fields || []).forEach((x) => { fc[x] = (fc[x] || 0) + 1; }));
    const link = (patch) => F.withQ("#/groups", { q: r.q.get("q") || "", type, f: fsel, ...patch });
    const byType = TAX.org_types.map((t) => [t, shown.filter((o) => o.type === t[0])]).filter(([, g]) => g.length);
    const other = shown.filter((o) => !TAX.org_types.some((t) => t[0] === o.type));
    return {
      title: S.nav_groups, keepScroll: true,
      html: F.head(esc(S.nav_groups), esc(S.groups_lede)) +
        `<div class="toolbar">${F.search("q", r.q.get("q"), S.search_groups)}${F.fieldSelect("f", fsel, S.field, fc)}</div>
        <div class="chips chips--wrap">${F.chipLink(link({ type: "" }), esc(S.all), !type)}${TAX.org_types.map((t) => (tc[t[0]] || type === t[0] ? F.chipLink(link({ type: type === t[0] ? "" : t[0] }), esc(F.zh() ? t[2] : t[1]), type === t[0], tc[t[0]] || 0) : "")).join("")}</div>
        <p class="count mono" aria-live="polite">${esc(S.n_groups(shown.length))}</p>
        ${byType.map(([t, g]) => F.section(esc(F.zh() ? t[2] : t[1]), `<p class="sec__lede">${esc(F.zh() ? t[4] : t[3])}</p><div class="ggrid">${g.map(F.groupTile).join("")}</div>`, { n: g.length })).join("")}
        ${other.length ? `<div class="ggrid">${other.map(F.groupTile).join("")}</div>` : ""}
        ${!shown.length ? (D.orgs.length ? `<p class="empty">${esc(S.empty)}</p>` : F.writing(S.nav_groups)) : ""}`,
    };
  };

  F.views.group = (r) => {
    const S = F.S();
    const o = F.orgById[r.args[0]];
    if (!o) return F.views.notfound();
    const works = F.sortWorks(D.works.filter((w) => (w.groups || []).includes(o.id)), "old");
    const ppl = (o.people_ids || []).map((id) => F.peopleById[id]).filter(Boolean);
    const named = (o.people || []).filter((n) => !ppl.some((p) => n.toLowerCase().includes(p.name.toLowerCase())));
    const note = F.L(o, "note");
    const meta = [F.typeName(o.type), F.zh() ? o.based_zh || o.based : o.based, o.founded ? (o.closed ? `${o.founded}–${o.closed}` : F.S().founded(o.founded)) : ""].filter(Boolean);
    return {
      title: o.name, nav: "groups", list: works,
      html: F.crumbs([[S.nav_groups, "#/groups"], [F.typeName(o.type), F.withQ("#/groups", { type: o.type })], [o.name, ""]]) +
        `<div class="gpage" style="--h:${F.hue((o.fields || [])[0])}">
          <div class="gpage__tile" aria-hidden="true"><span class="gtile__type mono">${esc(F.typeName(o.type))}</span><span class="gpage__name">${esc(o.name)}</span>${o.founded ? `<span class="gtile__meta mono">${esc(o.founded)}${o.closed ? "–" + esc(o.closed) : ""}</span>` : ""}</div>
          <div class="ppage__body"><h1 class="vhead__title" tabindex="-1">${esc(o.name)}</h1>
          <p class="count mono">${esc([...new Set(meta)].join(" · "))}</p>
          ${F.L(o, "description") ? `<p class="ppage__desc">${esc(F.L(o, "description"))}</p>` : F.details ? "" : F.loading()}
          ${note ? `<p class="term__note"><span class="term__lab mono">${esc(S.note)}</span> ${esc(note)}</p>` : ""}
          ${(o.known_for || []).length ? `<p class="term__aka"><span class="term__lab mono">${esc(S.known_for)}</span> ${esc(o.known_for.join(" · "))}</p>` : ""}
          ${ppl.length || named.length ? `<div class="term__rel"><span class="term__lab mono">${esc(S.nav_people)}</span><span class="chips">${ppl.map(F.personChip).join("")}${named.map((n) => `<span class="chip chip--plain">${esc(n)}</span>`).join("")}</span></div>` : ""}
          ${(o.fields || []).length ? `<div class="chips">${o.fields.map((f) => F.fieldChip(f)).join("")}</div>` : ""}
          ${o.url ? `<p class="links"><a href="${esc(o.url)}" target="_blank" rel="noopener">${esc(S.website)} ↗</a></p>` : ""}
        </div></div>
        ${F.section(esc(S.works_on_site), works.length ? F.grid(works) : `<p class="muted">${esc(S.no_works_yet)}</p>`, { n: works.length })}`,
    };
  };
})();
