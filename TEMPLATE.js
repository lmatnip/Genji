// ─────────────────────────────────────────────────────────────────────────────
// GENJI READER · PAGE DATA TEMPLATE
//
// Copy this file, rename it to data/YOUR-PAGE-ID.js,
// fill in the fields, and add an entry to data/registry.js.
// ─────────────────────────────────────────────────────────────────────────────

window.GENJI_PAGE = {

  // Must match the id in registry.js
  id: "ch1-SECTION-N",

  // Displayed in masthead and browser tab
  section_label:    "I. Section Title",
  section_label_jp: "日本語セクション名",

  // Optional short note shown above the passages (HTML allowed)
  intro: "",

  // ── Passages ───────────────────────────────────────────────────────────────
  // Each passage is one sentence or clause from the text.
  // jp: HTML string — wrap glossed words in <span class="word" data-gloss="KEY">TEXT</span>
  // en: Plain text (Waley translation)
  passages: [
    {
      jp: '<span class="word" data-gloss="izure">いづれ</span>の御時にか…',
      en: "At the court of an Emperor…",
    },
    // Add more passages as needed
  ],

  // ── Gloss data ─────────────────────────────────────────────────────────────
  // Keys must match the data-gloss attributes used in the passages above.
  glosses: {
    izure: {
      word:    "いづれ",
      reading: "izure",
      def:     "Which; whichever; some (unspecified). Here: 'a certain [reign].'",
      grammar: "Pronoun of indefinite reference. Combined with にか and an elided verb…",
    },
    // Add more entries as needed
  },

  // ── Optional grammar summary box ───────────────────────────────────────────
  // Shown below the passages. Leave as empty array [] to omit.
  grammar_notes: [
    // { jp: "〜けり", reading: "keri", note: "Narrative past auxiliary…" },
  ],
};
