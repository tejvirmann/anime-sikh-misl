<div align="center">

<img src="https://commons.wikimedia.org/wiki/Special:FilePath/%27Assembly_of_Sikhs_and_Sansar_Chand_of_Kangra%27,_attributed_to_Purkhu_of_Kangra,_ca.1780.jpg?width=1000" alt="Assembly of Sikhs and Sansar Chand of Kangra, c.1780" width="100%">

<sub>Assembly of Sikhs and Sansar Chand of Kangra, attributed to Purkhu of Kangra, c.1780 (Museum of Fine Arts, Boston; via Wikimedia Commons). A period original.</sub>

# ⚔️ Anime Sikh Misl

**A true-to-history anime about the fall and the rise: Banda Singh Bahadur (1708) to the Sikh Empire (1801).** <br>
*Scattered clans → hard years → a people who chose to stand together.*

`status: research done · 3 audio lessons drafted · season plan and lineage in progress`

</div>

---

## 🔥 Why this exists
Across the developed world, community has thinned out. People are alone, distrustful, and fighting each other while the real problems go unaddressed. The old systems are tired, new seeds have already sprouted, and the next generation should not be made weaker by the screens that made many of us duller. **Hard times make hard people, and the cycle turns.** We have forgotten our heroes. This show remembers them.

It is made for **anyone**, not only Sikhs. A viewer in Tokyo, Lagos or Texas should feel: *these were people like me, in a hard place, who chose each other.*

**Data sources:** [research/DATA-SOURCES.md](research/DATA-SOURCES.md) (every book, video and web page we draw on, with links).

### What we are making
- **Many stories, not one.** An ensemble of real people whose own timelines cross: warriors, mothers, bankers, farmers, enemies and outsiders. Like *Kingdom* and *Naruto*, many clans and villages with their own pride, slowly drawn together (in the way Hashirama's and Naruto's worlds are).
- **Pain, struggle and sacrifice shown honestly.** People forget what was paid. We show it, with care for young viewers.
- **Setup → release, like a punchline.** Every storyline plants a promise and pays it off: the return of Odysseus, or someone finally doing what they were put here to do, sometimes after generations. That relief is what makes people want to carry it forward.
- **No lies and no stretching.** Real events are the spine. Where sources disagree, we say so. Any invented element (e.g. a composite viewer-character) goes in a log, never presented as fact.
- **Art:** simple, light and clear in the manner of *Dragon Ball*, but with **clothing, weapons, architecture, nature and faces accurate to the time and the region**.

### Goals
Reconnect Sikh and Punjabi youth to their history · be a story the whole world can love · earn the trust of scholars and institutions (e.g. SGPC) · premiere at gurdwaras and community venues · a strong voice cast.

## 🗺️ The story we are telling
| Arc | Years | What changes |
|---|---|---|
| The Rising and the Fall | 1708–1716 | Banda Singh Bahadur rises, takes Sirhind, is captured and executed |
| Survival | 1716–1748 | Hunted in jungles and deserts; the Panth reunites; Nadir Shah |
| Coming together | 1748–1765 | Dal Khalsa, twelve misls; Ghallugharas; Sirhind (1764) and Lahore (1765) |
| The Confederacy | 1765–1799 | Misls rule, quarrel, ally; Delhi's Red Fort (1783); outsiders arrive |
| The Rise of Ranjit Singh | 1780–1801 | A boy chief and a kingmaking grandmother-in-law; Lahore (1799); Maharaja (1801) |

**Season plan (working):** Season 1 follows Jassa Singh Ahluwalia and the young people (present 1762–1786, flashbacks to Banda and the 1748 Dal Khalsa). Season 2 is Maharaja Ranjit Singh, 1799–1839, with flashbacks to how the empire formed. Details: [season-1.md](anime/bible/season-1.md), [season-2.md](anime/bible/season-2.md).

Out of scope for now: the Anglo-Sikh Wars and the 1839–49 collapse. The 60-second timeline: [research/findings/TIMELINE.md](research/findings/TIMELINE.md).

## 🎨 The look we are anchoring to
Accuracy comes from period pictures. Each image is labelled by when it was **made** (see [anime/art/art.md](anime/art/art.md)).

<table><tr>
<td width="33%"><img src="https://commons.wikimedia.org/wiki/Special:FilePath/Jassa_Singh_Ramgharia_with_sons.jpg?width=400"><br><sub>Jassa Singh Ramgarhia with sons. Late 1700s, attributed; check dating</sub></td>
<td width="33%"><img src="https://commons.wikimedia.org/wiki/Special:FilePath/%27Maharaja_Sansar_Chand_of_Kangra_Enjoys_Paintings_with_His_Courtiers%27_by_Purkhu_of_Kangra,_ca.1785%E2%80%9390.jpg?width=400"><br><sub>Sansar Chand's court at Kangra, c.1785–90. Period original</sub></td>
<td width="33%"><img src="https://commons.wikimedia.org/wiki/Special:FilePath/Painting_of_a_party_of_Sikhs,_Company_School,_ca.1817.jpg?width=400"><br><sub>A party of Sikhs, Company School, c.1817. A generation later: dress reference only</sub></td>
</tr></table>

## 🧭 Master view: everything in this folder, and what it is for

Two halves: **`research/`** is what is true. **`anime/`** is what we are making from it. Status tags: ✅ built · 🟡 draft · ⬜ not started.

```
sikh-misl/
├── README.md                     this page
├── .gitignore                    what git tracks (docs, findings, anime inputs, small code) and ignores (books, images, keys)
│
├── research/                     WHAT HAPPENED
│   ├── README.md                 how to run scripts (from this folder)
│   ├── DATA-SOURCES.md           table of every source: title, author, link, type
│   ├── .env                      API key (git-ignored; never print or commit)
│   ├── findings/                 what we learned
│   │   ├── explore.html          the one window: people, filters, stories, cards
│   │   ├── cards/                3,652 story cards S-xxxx.md/.html + INDEX.csv
│   │   ├── ALL-STORIES.csv       all 3,655 stories as a table
│   │   ├── CATALOG.md            ~58 hand-picked stories, checked against pages
│   │   ├── CHARACTERS.md · TIMELINE.md · CANDIDATES.md · MEDIA.md · stories.md
│   │   ├── EUROPEANS.md · european_involvement_sikh_misls.md    outsiders, verified
│   │   ├── CAULDRON-PROJECTED-TLDRS.md    projected chapter notes for the Sarbpreet Singh book
│   │   ├── lessons/              3 drafted audio lessons + TLDR.md + audio/
│   │   └── deep-dives/           DEPTH, LISTEN, PERSPECTIVES, TARUNA-DAL-JATHAS
│   ├── data/                     the machine room (local only, git-ignored except code)
│   │   ├── raw/ text/ text-clean/ text-web/ web/    ~35 books and web pages: PDFs, page text, cleaned text
│   │   ├── translation/          English translations of Gian Singh's four books + scripts
│   │   ├── index/                search.py, search.db, build scripts, MASTER-INDEX.md
│   │   ├── extract/ glossary/ catalogue/ triage/    story extraction, name lists, source triage
│   │   └── video/                transcripts of the video sources
│   └── other/                    project paperwork
│       ├── PLAN.md               the phases and what comes next
│       ├── docs/                 SOURCES.md, SEARCH.md, EXTRACTION-PLAN.md
│       ├── history/              status.md (log and skipped items), history.md, sources.md, the original of the 18th-century guide
│       ├── notes/                scholar and period notes
│       ├── me/scratchpad.md      owner's scratch
│       └── videos/               one reference video
│
└── anime/                        THE SHOW  (see anime/README.md for the inputs checklist)
    ├── README.md                 13 inputs an AI-era anime needs, with status
    ├── bible/                    pitch.md, series-bible.md, season-1/2/3.md
    ├── storylines/               storylines.md, connections.md (mentorship)
    ├── characters/               characters.md, NON-MISL-CHARACTERS.md, relationships.html, lineage.html
    ├── world/                    timeline.html, SLICE-OF-LIFE.md, 18th_century_punjab_story_guide.md
    ├── scripts/                  episode-1.md
    └── art/                      moodboard (sikh-misl-anime.mb + content/, keep together), art.md,
                                  period-art research guide, accuracy/ (dialogue, dress, music)
```

### What each part is for

| Part | Use it to | Status |
|---|---|---|
| `research/findings/explore.html` | Find any story by person, year, kind or theme | ✅ |
| `research/findings/cards/` | Cite one story: TL;DR, characters, where to read it | ✅ 3,652 cards |
| `research/findings/CATALOG.md`, `EUROPEANS.md` | Start from hand-checked stories and outsiders | ✅ |
| `research/findings/lessons/` | Listen to or review the whole history in three parts | 🟡 |
| `research/findings/deep-dives/` | Depth, perspectives, the five jathas | 🟡 |
| `research/data/index/search.py` | Keyword-search ~32 books and video transcripts with page citations | ✅ |
| `research/data/translation/` | Read Gian Singh in English | ✅ machine-translated, unreviewed |
| `research/other/history/status.md` | See what was done, skipped and why | ✅ |
| `anime/bible/` | Fix premise, tone, seasons, the 16-episode pitch | 🟡 |
| `anime/storylines/` | Layer many threads, as in Naruto; map mentors | 🟡 |
| `anime/characters/` | Cast, outsiders, who-taught-whom | 🟡 no design sheets yet |
| `anime/world/` | Timeline, light episodes, period guide | 🟡 |
| `anime/scripts/` | Episode scripts; later shot lists | 🟡 episode 1 only |
| `anime/art/` | Look, moodboard, accuracy rules for speech, dress, music | 🟡 no style frame yet |
| `anime/production/` (to create) | Shot tracker, tool and cost log, review gates | ⬜ |

**Git:** the `.gitignore` tracks only docs, findings, anime text files and small code. Books, OCR text, translations, the search database, images, videos, `.env` and `.venv` stay local. Nothing has been committed or staged by the restructure.

## 📖 `research/findings/`: what is valuable in it

**Where the data comes from:** [research/DATA-SOURCES.md](research/DATA-SOURCES.md) is a table of every book, video and web page, with author, link and type.

**One window for everything:** run `open research/findings/explore.html`. Pick a person on the left (or search, or filter by how widely a story is told, year, kind, theme), the middle shows the matching stories in time order, and clicking a story opens its full card on the right. Click a name on a card to jump to that person. The intensity guide (0–3, rough, set by the model reading the pages) is only for planning kid-friendly episodes.

| Asset | What it is | Use it for | Trust |
|---|---|---|---|
| [explore.html](research/findings/explore.html) | **The one window**: people, filters, story list and card reader together | Everything below, in one place | Machine-made, a search tool |
| [cards/](research/findings/cards/) | **3,652 story cards** (`S-0001…`): TL;DR, time, place, characters, context, paragraph, where to read it (book, page, how to open), kid notes, visual hooks. `INDEX.csv` is the table. Ranked by how widely a story is told, so `S-0001` is the most-told | Reading a story; checking its source | Machine-written, **unchecked by a person**; 81% have a verified quote |
| [ALL-STORIES.csv](research/findings/ALL-STORIES.csv) | The same 3,655 stories as a spreadsheet | Sorting and counting | Same |
| [CATALOG.md](research/findings/CATALOG.md) | ~58 hand-picked stories (wacky, uniting, historic, ugly) with page citations | The shortlist to start from | Checked by hand against pages |
| [EUROPEANS.md](research/findings/EUROPEANS.md) | Outsiders in the misl world: Thomas, Forster, Samru, Madec, Browne, with each claim in the owner's note verified or corrected | Outsider's-eye stories | **Hand-verified from pages** |
| [CHARACTERS.md](research/findings/CHARACTERS.md) | Who is who, by side | Cast list | Hand-made |
| [TIMELINE.md](research/findings/TIMELINE.md) | Banda to the empire, dated, sourced | Story order | Hand-made |
| [CANDIDATES.md](research/findings/CANDIDATES.md) | Leads not yet verified | Finding more | Unverified |
| [lessons/](research/findings/lessons/) | Three drafted audio lessons (whole story, wider world, the confederacy); [TLDR.md](research/findings/lessons/TLDR.md) is the quick read | Listening, reviewing the narrative | Drafted from cards; tags ✅ ◻ ⚠ mark source strength |
| [lineage.html](anime/characters/lineage.html) | Board of who taught whom, Guru era to the empire, with season columns | Mentor chains, character payoff | Hand-built from cards; unverified links flagged |
| [timeline.html](anime/world/timeline.html), [relationships.html](anime/characters/relationships.html) | Event timeline and lifeline chart | Story order, who overlaps whom | Hand-made |
| [MEDIA.md](research/findings/MEDIA.md) | Tracker of films, TV and books about the period | Finding existing adaptations | Web search only; none set in the misl era found |
| [stories.md](research/findings/stories.md) | Rules for story work + the invented-elements log | Writing | n/a |

**How to trust a card:** each says how many books and independent traditions tell the story. One source only = a lead. Gian Singh and Bhangu count as one tradition (the first draws on the second). Cards from Persian or British sources show the opposition's view. Always open the cited page before you write the scene.

## 🔎 Search the knowledge base
About 32 books (including Surjit Singh Gandhi's *Sikhs in the Eighteenth Century*, OCR'd but not yet carded), 4 video transcripts and web pages, including English translations of Giani Gian Singh's four Punjabi volumes, sit in one local SQLite database (`research/data/index/search.db`). Guide: [research/other/docs/SEARCH.md](research/other/docs/SEARCH.md).

```bash
cd research/data
.venv/bin/python index/search.py "ala singh patiala" -n 5     # keyword search with page citations
.venv/bin/python index/search.py "sirhind" --src banda        # limit to one source
```
Citation format and trust tiers: [research/other/docs/SOURCES.md](research/other/docs/SOURCES.md). An MCP server is planned.

**New machine:** data folders are git-ignored (copyrighted books, large files), so a fresh clone has docs, stories and code but not the books. An `ANTHROPIC_API_KEY` in `research/.env` (ignored) is needed only to re-run extraction.

## 🔒 Repo
Private. Tracked: docs, `research/findings/`, `anime/`, small scripts, plans. Ignored: books, OCR text, translations, database, `.env`, `.venv`.
