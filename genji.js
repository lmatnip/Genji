// ─────────────────────────────────────────────────────────────────────────────
// GENJI READER · ENGINE
// Reads window.GENJI_REGISTRY and window.GENJI_PAGE, builds the reader UI.
// ─────────────────────────────────────────────────────────────────────────────

(function () {

  // ── Utility: get ?page= from URL ──────────────────────────────────────────
  function getPageId() {
    var params = new URLSearchParams(window.location.search);
    return params.get('page');
  }

  // ── Flatten all published pages from registry into ordered list ───────────
  function getPublishedPages(registry) {
    var list = [];
    registry.chapters.forEach(function (ch) {
      ch.sections.forEach(function (sec) {
        sec.pages.forEach(function (p) {
          if (p.published) list.push({ id: p.id, short: p.short, chapter: ch, section: sec });
        });
      });
    });
    return list;
  }

  // ── Find a page entry in the flat list ────────────────────────────────────
  function findPageIndex(list, id) {
    for (var i = 0; i < list.length; i++) {
      if (list[i].id === id) return i;
    }
    return -1;
  }

  // ── Build reader URL ──────────────────────────────────────────────────────
  function readerUrl(id) {
    return 'reader.html?page=' + id;
  }

  // ── Load page data script dynamically ─────────────────────────────────────
  function loadPageData(id, callback) {
    window.GENJI_PAGE = null;
    var script = document.getElementById('page-data-script');
    // Remove old script if it exists, create fresh
    if (script) script.remove();
    var s = document.createElement('script');
    s.id = 'page-data-script';
    s.src = 'data/' + id + '.js';
    s.onload = callback;
    s.onerror = function () {
      document.getElementById('passages-area').innerHTML =
        '<div class="intro-note"><strong>Page not found.</strong> The data file for <code>' + id + '</code> could not be loaded. '
        + 'Make sure <code>data/' + id + '.js</code> exists.</div>';
    };
    document.head.appendChild(s);
  }

  // ── Render the page once data is loaded ───────────────────────────────────
  function renderPage(pageEntry, idx, allPages) {
    var pd = window.GENJI_PAGE;
    if (!pd) return;

    // Masthead + breadcrumb
    document.title = pd.section_label + ' · 源氏物語';
    document.getElementById('mast-section').textContent    = pd.section_label;
    document.getElementById('mast-section-jp').textContent = pd.section_label_jp || '';
    document.getElementById('bc-chapter').textContent      = pageEntry.chapter.title_jp + ' · ' + pageEntry.chapter.title_en;
    document.getElementById('bc-section').textContent      = pageEntry.section.label;

    // Intro note
    var introArea = document.getElementById('intro-area');
    if (pd.intro) {
      introArea.innerHTML = '<div class="intro-note">' + pd.intro + '</div>';
    } else {
      introArea.innerHTML = '';
    }

    // Section label
    document.getElementById('section-label').textContent =
      pd.section_label + (pd.section_label_jp ? ' · ' + pd.section_label_jp : '');

    // Passages
    var passagesArea = document.getElementById('passages-area');
    passagesArea.innerHTML = '';
    pd.passages.forEach(function (p, i) {
      var div = document.createElement('div');
      div.className = 'passage';
      div.id = 'passage-' + i;
      div.innerHTML =
        '<span class="passage-num">Passage ' + (i + 1) + '</span>'
        + '<div class="passage-body">'
        +   '<div class="col-jp">'
        +     '<div class="col-label">Classical Japanese · 古文</div>'
        +     '<div class="jp-text">' + p.jp + '</div>'
        +   '</div>'
        +   '<div class="col-en">'
        +     '<div class="col-label">English · Arthur Waley (1925)</div>'
        +     '<div class="en-text">' + p.en + '</div>'
        +     '<div class="waley-credit">Trans. Arthur Waley, <em>The Tale of Genji</em> (1925)</div>'
        +   '</div>'
        + '</div>'
        + '<div class="gloss-panel"></div>';
      passagesArea.appendChild(div);
    });

    // Grammar notes box
    var grammarArea = document.getElementById('grammar-area');
    if (pd.grammar_notes && pd.grammar_notes.length > 0) {
      var items = pd.grammar_notes.map(function (g) {
        return '<div class="grammar-item">'
          + '<span class="gi-jp">' + g.jp + '</span> '
          + '<span class="gi-rd">' + g.reading + '</span><br>'
          + g.note
          + '</div>';
      }).join('');
      grammarArea.innerHTML = '<div class="grammar-box"><h3>Grammar notes</h3><div class="grammar-grid">' + items + '</div></div>';
    } else {
      grammarArea.innerHTML = '';
    }

    // Navigation
    var prev = idx > 0 ? allPages[idx - 1] : null;
    var next = idx < allPages.length - 1 ? allPages[idx + 1] : null;
    var navPrev = document.getElementById('nav-prev');
    var navNext = document.getElementById('nav-next');
    if (prev) {
      navPrev.href = readerUrl(prev.id);
      navPrev.textContent = '← ' + prev.short;
      navPrev.classList.remove('disabled');
    } else {
      navPrev.removeAttribute('href');
      navPrev.textContent = '←';
      navPrev.classList.add('disabled');
    }
    if (next) {
      navNext.href = readerUrl(next.id);
      navNext.textContent = next.short + ' →';
      navNext.classList.remove('disabled');
    } else {
      navNext.removeAttribute('href');
      navNext.textContent = '→';
      navNext.classList.add('disabled');
    }

    // Wire up gloss interaction
    initGloss(pd.glosses || {});
  }

  // ── Gloss interaction ─────────────────────────────────────────────────────
  function initGloss(glosses) {
    var activePanel = null;
    var activeWord  = null;

    function closeGloss() {
      if (activePanel) { activePanel.classList.remove('open'); activePanel.innerHTML = ''; activePanel = null; }
      if (activeWord)  { activeWord.classList.remove('active'); activeWord = null; }
    }
    window.closeGloss = closeGloss;

    document.querySelectorAll('.word').forEach(function (el) {
      el.addEventListener('click', function (e) {
        e.stopPropagation();
        var key  = this.dataset.gloss;
        var data = glosses[key];
        if (!data) return;

        var panel = this.closest('.passage').querySelector('.gloss-panel');
        if (!panel) return;

        if (activeWord)  activeWord.classList.remove('active');
        if (activePanel && activePanel !== panel) { activePanel.classList.remove('open'); activePanel.innerHTML = ''; }

        if (activePanel === panel && activeWord === this) { closeGloss(); return; }

        this.classList.add('active');
        activeWord  = this;
        activePanel = panel;

        panel.innerHTML =
          '<button class="gloss-close" onclick="closeGloss()">close ×</button>'
          + '<div class="gloss-word">'    + data.word    + '</div>'
          + '<div class="gloss-reading">' + data.reading + '</div>'
          + '<div class="gloss-def">'     + data.def     + '</div>'
          + '<div class="gloss-grammar">' + data.grammar + '</div>';
        panel.classList.add('open');
        setTimeout(function () { panel.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); }, 50);
      });
    });

    document.addEventListener('click', closeGloss);
  }

  // ── Main entry point ──────────────────────────────────────────────────────
  // Only runs on reader.html (where GENJI_REGISTRY is available and ?page= is expected)
  if (!window.GENJI_REGISTRY) return;

  var pageId = getPageId();
  if (!pageId) {
    window.location.href = 'index.html';
    return;
  }

  var allPages = getPublishedPages(window.GENJI_REGISTRY);
  var idx      = findPageIndex(allPages, pageId);

  if (idx === -1) {
    document.getElementById('passages-area').innerHTML =
      '<div class="intro-note"><strong>Unknown page:</strong> "' + pageId + '" is not in the registry. '
      + 'Check that registry.js includes this id and that published is set to true.</div>';
    return;
  }

  var pageEntry = allPages[idx];

  loadPageData(pageId, function () {
    renderPage(pageEntry, idx, allPages);
  });

})();
