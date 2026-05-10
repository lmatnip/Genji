// ─────────────────────────────────────────────────────────────────────────────
// GENJI READER · PAGE REGISTRY
//
// To add a new page:
//   1. Create data/YOUR-ID.js following the template in data/TEMPLATE.js
//   2. Add one entry to the CHAPTERS array below
//   3. Done — navigation and the table of contents update automatically
// ─────────────────────────────────────────────────────────────────────────────

window.GENJI_REGISTRY = {

  // Site metadata
  meta: {
    title_jp:  "源氏物語",
    title_en:  "The Tale of Genji",
    author:    "Murasaki Shikibu · c. 1008",
    about:     "A parallel classical Japanese / English reader for Chapter 1 (桐壺, Kiritsubo). Japanese text is public domain. English translation by Arthur Waley (1925), public domain. Grammatical glosses compiled for study purposes. For full scholarly annotation see <a href='https://genji.auburn.edu' target='_blank'>genji.auburn.edu</a> (Chris Kern).",
  },

  // ── Chapter structure ──────────────────────────────────────────────────────
  // Each chapter has sections; each section has pages.
  // published: true  → linked in TOC and included in prev/next navigation
  // published: false → shown greyed-out in TOC, excluded from navigation
  //
  // id must match the filename: data/{id}.js
  chapters: [
    {
      number: 1,
      title_jp: "桐壺",
      title_en: "Kiritsubo · Chapter 1",
      sections: [
        {
          label: "I. The Emperor and Kiritsubo",
          label_jp: "帝と桐壺更衣",
          pages: [
            { id: "ch1-i-1",  short: "I · 1",  published: true },
            { id: "ch1-i-2",  short: "I · 2",  published: true },
            { id: "ch1-i-3",  short: "I · 3",  published: true },
            { id: "ch1-i-4",  short: "I · 4",  published: true },
          ]
        },
        {
          label: "II. The Birth of Genji",
          label_jp: "源氏の誕生",
          pages: [
            { id: "ch1-ii-1", short: "II · 1", published: true },
            { id: "ch1-ii-2", short: "II · 2", published: true },
          ]
        },
        {
          label: "III. Genji Turns Three",
          label_jp: "源氏三歳",
          pages: [
            { id: "ch1-iii",  short: "III",    published: true },
          ]
        },
        {
          label: "IV. The Illness and Death of Kiritsubo",
          label_jp: "桐壺の死",
          pages: [
            { id: "ch1-iv-1", short: "IV · 1", published: true },
            { id: "ch1-iv-2", short: "IV · 2", published: true },
            { id: "ch1-iv-3", short: "IV · 3", published: true },
            { id: "ch1-iv-4", short: "IV · 4", published: true },
          ]
        },
        {
          label: "V. Kiritsubo's Funeral",
          label_jp: "桐壺の葬儀",
          pages: [
            { id: "ch1-v-1",  short: "V · 1",  published: true },
            { id: "ch1-v-2",  short: "V · 2",  published: true },
          ]
        },
        {
          label: "VI. Yugei no Myōbu Visits Kiritsubo's Mother",
          label_jp: "靫負命婦の訪問",
          pages: [
            { id: "ch1-vi-1", short: "VI",     published: false },
          ]
        },
        {
          label: "VII. Myōbu Returns; the Emperor's Sorrow",
          label_jp: "帝の悲しみ",
          pages: [
            { id: "ch1-vii-1", short: "VII",   published: false },
          ]
        },
        {
          label: "VIII. Genji Comes to the Palace",
          label_jp: "源氏の入内",
          pages: [
            { id: "ch1-viii-1", short: "VIII", published: false },
          ]
        },
        {
          label: "IX. Genji Visits the Physiognomist",
          label_jp: "観相",
          pages: [
            { id: "ch1-ix-1", short: "IX",     published: false },
          ]
        },
        {
          label: "X. Fujitsubo Comes to the Palace",
          label_jp: "藤壺の入内",
          pages: [
            { id: "ch1-x-1",  short: "X",      published: false },
          ]
        },
        {
          label: "XI. Genji's Coming of Age",
          label_jp: "源氏の元服",
          pages: [
            { id: "ch1-xi-1", short: "XI",     published: false },
          ]
        },
        {
          label: "XII. Epilogue",
          label_jp: "後記",
          pages: [
            { id: "ch1-xii-1", short: "XII",   published: false },
          ]
        },
      ]
    }
    // Future chapters go here — same structure
  ]
};
