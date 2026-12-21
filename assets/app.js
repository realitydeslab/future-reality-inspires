/* Future Reality Inspire: loader. index.html loads this file with the build's ?v= stamp; the modules below load with the same
   stamp, in order, so that a rebuild busts every cache at once. Each module adds to window.FRI; js/main.js boots the site.
   Modules (assets/js/):
     core.js            data, language, theme, routing helpers, text helpers, lazy lists, the two lazy JSON files
     cards.js           thumbnails (the media rules), work / person / group / concept cards, chips
     views-home.js      atlas, what's new, starred (+ export)
     views-works.js     field pages, works (search and facets), papers
     views-history.js   history: eras, milestones, classic works, people, year-by-year list
     views-glossary.js  concepts, concept page, distinction tables, models, model page
     views-methods.js   method family tree (SVG), method panel, list fallback, qualities, matrix
     views-lineage.js   family tree of masters and schools (speculative, critical, fictional design as RTD)
     views-people.js    people, person page, groups, group page
     dialog.js          the work dialog
     main.js            navigation, router, events, boot */
(() => {
  const me = document.currentScript;
  const v = (me && me.src.split("?v=")[1]) || "";
  const mods = ["core", "cards", "views-home", "views-works", "views-history", "views-glossary", "views-methods", "views-lineage", "views-highlights", "views-meta", "views-quality", "views-people", "dialog", "main"];
  for (const m of mods) {
    const s = document.createElement("script");
    s.src = `assets/js/${m}.js${v ? "?v=" + v : ""}`;
    s.async = false;
    document.head.append(s);
  }
})();
