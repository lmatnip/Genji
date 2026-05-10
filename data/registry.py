# GENJI READER · REGISTRY
# To add a page: create data/YOUR-ID.py, then add an entry below
# with published=True. Run build.py to regenerate HTML.

REGISTRY = {
    "meta": {
        "title_jp": "源氏物語",
        "title_en": "The Tale of Genji",
        "about": "A parallel classical Japanese / English reader for Chapter 1 (桐壺, Kiritsubo). "
                 "Japanese text is public domain. English translation by Arthur Waley (1925), public domain. "
                 "Grammatical glosses compiled for study purposes. "
                 "For full scholarly annotation see <a href='https://genji.auburn.edu' target='_blank'>genji.auburn.edu</a> (Chris Kern).",
    },
    "chapters": [
        {
            "number": 1,
            "title_jp": "桐壺",
            "title_en": "Kiritsubo · Chapter 1",
            "sections": [
                {
                    "label": "I. The Emperor and Kiritsubo",
                    "label_jp": "帝と桐壺更衣",
                    "pages": [
                        {"id": "ch1-i-1",  "short": "I · 1",  "published": True},
                        {"id": "ch1-i-2",  "short": "I · 2",  "published": True},
                        {"id": "ch1-i-3",  "short": "I · 3",  "published": True},
                        {"id": "ch1-i-4",  "short": "I · 4",  "published": True},
                    ],
                },
                {
                    "label": "II. The Birth of Genji",
                    "label_jp": "源氏の誕生",
                    "pages": [
                        {"id": "ch1-ii-1", "short": "II · 1", "published": True},
                        {"id": "ch1-ii-2", "short": "II · 2", "published": True},
                    ],
                },
                {
                    "label": "III. Genji Turns Three",
                    "label_jp": "源氏三歳",
                    "pages": [
                        {"id": "ch1-iii",  "short": "III",    "published": True},
                    ],
                },
                {
                    "label": "IV. The Illness and Death of Kiritsubo",
                    "label_jp": "桐壺の死",
                    "pages": [
                        {"id": "ch1-iv-1", "short": "IV · 1", "published": True},
                        {"id": "ch1-iv-2", "short": "IV · 2", "published": True},
                        {"id": "ch1-iv-3", "short": "IV · 3", "published": True},
                        {"id": "ch1-iv-4", "short": "IV · 4", "published": True},
                    ],
                },
                {
                    "label": "V. Kiritsubo's Funeral",
                    "label_jp": "桐壺の葬儀",
                    "pages": [
                        {"id": "ch1-v-1",  "short": "V · 1",  "published": True},
                        {"id": "ch1-v-2",  "short": "V · 2",  "published": True},
                    ],
                },
                {
                    "label": "VI. Yugei no Myōbu Visits Kiritsubo's Mother",
                    "label_jp": "靫負命婦の訪問",
                    "pages": [
                        {"id": "ch1-vi-1", "short": "VI",     "published": False},
                    ],
                },
                {
                    "label": "VII. Myōbu Returns; the Emperor's Sorrow",
                    "label_jp": "帝の悲しみ",
                    "pages": [
                        {"id": "ch1-vii-1", "short": "VII",   "published": False},
                    ],
                },
                {
                    "label": "VIII. Genji Comes to the Palace",
                    "label_jp": "源氏の入内",
                    "pages": [
                        {"id": "ch1-viii-1", "short": "VIII", "published": False},
                    ],
                },
                {
                    "label": "IX. Genji Visits the Physiognomist",
                    "label_jp": "観相",
                    "pages": [
                        {"id": "ch1-ix-1", "short": "IX",     "published": False},
                    ],
                },
                {
                    "label": "X. Fujitsubo Comes to the Palace",
                    "label_jp": "藤壺の入内",
                    "pages": [
                        {"id": "ch1-x-1",  "short": "X",      "published": False},
                    ],
                },
                {
                    "label": "XI. Genji's Coming of Age",
                    "label_jp": "源氏の元服",
                    "pages": [
                        {"id": "ch1-xi-1", "short": "XI",     "published": False},
                    ],
                },
                {
                    "label": "XII. Epilogue",
                    "label_jp": "後記",
                    "pages": [
                        {"id": "ch1-xii-1", "short": "XII",   "published": False},
                    ],
                },
            ],
        },
    ],
}
