#!/usr/bin/env python3
"""
GENJI READER · BUILD SCRIPT
============================
Run this script whenever you add a new page:

    python3 build.py

It reads data/registry.py and data/ch1-*.py, then writes one HTML
file per published page plus index.html.

Requirements: Python 3.6+, no external libraries needed.
"""

import os, json, re

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(ROOT, "data")

# ── Load registry ─────────────────────────────────────────────────────────────
exec_globals = {}
with open(os.path.join(DATA_DIR, "registry.py")) as f:
    exec(f.read(), exec_globals)
REGISTRY = exec_globals["REGISTRY"]

# ── Flatten published pages ───────────────────────────────────────────────────
def get_published_pages(registry):
    pages = []
    for ch in registry["chapters"]:
        for sec in ch["sections"]:
            for p in sec["pages"]:
                if p["published"]:
                    pages.append({
                        "id": p["id"],
                        "short": p["short"],
                        "chapter": ch,
                        "section": sec,
                    })
    return pages

ALL_PAGES = get_published_pages(REGISTRY)

def page_url(pid):
    return pid + ".html"

# ── Load page data ────────────────────────────────────────────────────────────
def load_page(pid):
    path = os.path.join(DATA_DIR, pid + ".py")
    g = {}
    with open(path) as f:
        exec(f.read(), g)
    return g["PAGE"]

# ── CSS (inlined for portability) ─────────────────────────────────────────────
def read_css():
    with open(os.path.join(ROOT, "genji.css")) as f:
        return f.read()

# ── Build a passage block ─────────────────────────────────────────────────────
def build_passage(i, p):
    return f"""
<div class="passage" id="passage-{i}">
  <span class="passage-num">Passage {i+1}</span>
  <div class="passage-body">
    <div class="col-jp">
      <div class="col-label">Classical Japanese · 古文</div>
      <div class="jp-text">{p['jp']}</div>
    </div>
    <div class="col-en">
      <div class="col-label">English · Arthur Waley (1925)</div>
      <div class="en-text">{p['en']}</div>
      <div class="waley-credit">Trans. Arthur Waley, <em>The Tale of Genji</em> (1925)</div>
    </div>
  </div>
  <div class="gloss-panel"></div>
</div>"""

# ── Build grammar notes box ───────────────────────────────────────────────────
def build_grammar_box(notes):
    if not notes:
        return ""
    items = "".join(
        f'<div class="grammar-item"><span class="gi-jp">{n["jp"]}</span> '
        f'<span class="gi-rd">{n["reading"]}</span><br>{n["note"]}</div>'
        for n in notes
    )
    return f'<div class="grammar-box"><h3>Grammar notes</h3><div class="grammar-grid">{items}</div></div>'

# ── Build navigation ──────────────────────────────────────────────────────────
def build_nav(idx):
    prev = ALL_PAGES[idx-1] if idx > 0 else None
    nxt  = ALL_PAGES[idx+1] if idx < len(ALL_PAGES)-1 else None
    pl = f'<a class="nav-btn" href="{page_url(prev["id"])}">← {prev["short"]}</a>' if prev \
         else '<span class="nav-btn disabled">←</span>'
    nl = f'<a class="nav-btn" href="{page_url(nxt["id"])}">{nxt["short"]} →</a>' if nxt \
         else '<span class="nav-btn disabled">→</span>'
    return f"""
<div class="page-nav">
  {pl}
  <span class="nav-center"><a href="index.html">↑ contents</a></span>
  {nl}
</div>"""

# ── Gloss JS ──────────────────────────────────────────────────────────────────
GLOSS_JS = """
(function(){
  var ap=null,aw=null;
  function close(){
    if(ap){ap.classList.remove('open');ap.innerHTML='';ap=null;}
    if(aw){aw.classList.remove('active');aw=null;}
  }
  window.closeGloss=close;
  document.querySelectorAll('.word').forEach(function(el){
    el.addEventListener('click',function(e){
      e.stopPropagation();
      var k=this.dataset.gloss, d=window.GD[k];
      if(!d) return;
      var panel=this.closest('.passage').querySelector('.gloss-panel');
      if(!panel) return;
      if(aw) aw.classList.remove('active');
      if(ap&&ap!==panel){ap.classList.remove('open');ap.innerHTML='';}
      if(ap===panel&&aw===this){close();return;}
      this.classList.add('active'); aw=this; ap=panel;
      panel.innerHTML='<button class="gloss-close" onclick="closeGloss()">close ×</button>'
        +'<div class="gloss-word">'+d.word+'</div>'
        +'<div class="gloss-reading">'+d.reading+'</div>'
        +'<div class="gloss-def">'+d.def+'</div>'
        +'<div class="gloss-grammar">'+d.grammar+'</div>';
      panel.classList.add('open');
      setTimeout(function(){panel.scrollIntoView({behavior:'smooth',block:'nearest'});},50);
    });
  });
  document.addEventListener('click',close);
})();
"""

# ── Build one reader page ─────────────────────────────────────────────────────
def build_reader_page(entry, idx):
    pd = load_page(entry["id"])
    ch = entry["chapter"]
    sec = entry["section"]

    intro_html = f'<div class="intro-note">{pd["intro"]}</div>' if pd.get("intro") else ""
    passages_html = "".join(build_passage(i, p) for i, p in enumerate(pd["passages"]))
    grammar_html = build_grammar_box(pd.get("grammar_notes", []))
    nav_html = build_nav(idx)
    gloss_json = json.dumps(pd.get("glosses", {}), ensure_ascii=False)

    section_label = pd["section_label"]
    section_label_jp = pd.get("section_label_jp", "")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{section_label} · 源氏物語</title>
<link rel="stylesheet" href="genji.css">
</head>
<body>
<div class="masthead">
  <span class="masthead-jp">源氏物語</span>
  <span class="masthead-sub">The Tale of Genji · Murasaki Shikibu · c. 1008</span>
  <span class="masthead-section">{section_label}</span>
  <span class="masthead-section-jp">{section_label_jp}</span>
</div>
<div class="breadcrumb">
  <a href="index.html">Contents</a>
  <span class="sep">›</span>
  <span>{ch['title_jp']} · {ch['title_en']}</span>
  <span class="sep">›</span>
  <span>{sec['label']}</span>
</div>
<div class="hint-bar">Click any <span>underlined word</span> in the Japanese text to see its reading, meaning, and grammatical notes.</div>
<div class="main">
  <div class="section-label">{section_label}{' · ' + section_label_jp if section_label_jp else ''}</div>
  {intro_html}
  {passages_html}
  {grammar_html}
  {nav_html}
</div>
<footer>
  Japanese text: <em>Genji Monogatari</em>, Murasaki Shikibu, c. 1008 · Public domain ·
  English: Arthur Waley (1925) · Public domain ·
  Glosses compiled for study ·
  Annotation: <a href="https://genji.auburn.edu" target="_blank">genji.auburn.edu</a> (Chris Kern)
</footer>
<script>window.GD={gloss_json};</script>
<script>{GLOSS_JS}</script>
</body>
</html>"""

# ── Build index page ──────────────────────────────────────────────────────────
def build_index():
    meta = REGISTRY["meta"]
    chapters_html = ""
    for ch in REGISTRY["chapters"]:
        sections_html = ""
        for sec in ch["sections"]:
            pages_html = ""
            for p in sec["pages"]:
                if p["published"]:
                    pages_html += f'<a href="{page_url(p["id"])}">{p["short"]}</a> '
                else:
                    pages_html += f'<span class="unpub">{p["short"]}</span> '
            sections_html += f"""
<div class="toc-section-group">
  <div class="toc-section-title">{sec['label']} <span class="jp">· {sec['label_jp']}</span></div>
  <div class="toc-pages">{pages_html}</div>
</div>"""
        chapters_html += f"""
<div class="toc-chapter-block">
  <div class="toc-chapter-header">
    <span class="jp">{ch['title_jp']}</span>
    <span class="en">{ch['title_en']}</span>
  </div>
  {sections_html}
</div>"""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>源氏物語 · The Tale of Genji · Contents</title>
<link rel="stylesheet" href="genji.css">
</head>
<body>
<div class="masthead">
  <span class="masthead-jp">源氏物語</span>
  <span class="masthead-sub">The Tale of Genji · Murasaki Shikibu · c. 1008</span>
  <span class="masthead-section" style="font-style:normal;letter-spacing:.15em;font-size:1rem;">Parallel Text Reader</span>
</div>
<div class="main">
  <div class="index-intro">{meta['about']}</div>
  {chapters_html}
</div>
<footer>
  Japanese text: <em>Genji Monogatari</em>, Murasaki Shikibu, c. 1008 · Public domain ·
  English: Arthur Waley (1925) · Public domain ·
  Glosses compiled for study ·
  Annotation: <a href="https://genji.auburn.edu" target="_blank">genji.auburn.edu</a> (Chris Kern)
</footer>
</body>
</html>"""

# ── Main ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # Write index
    with open(os.path.join(ROOT, "index.html"), "w") as f:
        f.write(build_index())
    print("wrote index.html")

    # Write reader pages
    for idx, entry in enumerate(ALL_PAGES):
        html = build_reader_page(entry, idx)
        out = os.path.join(ROOT, entry["id"] + ".html")
        with open(out, "w") as f:
            f.write(html)
        print(f"wrote {entry['id']}.html")

    print(f"\nDone — {len(ALL_PAGES)} reader pages + index.html")
