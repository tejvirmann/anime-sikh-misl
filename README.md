<div align="center">

<img src="https://commons.wikimedia.org/wiki/Special:FilePath/%27Assembly_of_Sikhs_and_Sansar_Chand_of_Kangra%27,_attributed_to_Purkhu_of_Kangra,_ca.1780.jpg?width=1000" alt="Assembly of Sikhs and Sansar Chand of Kangra, c.1780" width="100%">

<sub>Assembly of Sikhs and Sansar Chand of Kangra, attributed to Purkhu of Kangra, c.1780 (Museum of Fine Arts, Boston; via Wikimedia Commons). A period original.</sub>

# ⚔️ Anime Sikh Misl

**A true-to-history anime about the fall and the rise: Banda Singh Bahadur (1708) to the Sikh Empire (1801).** <br>
*Scattered clans → hard years → a people who chose to stand together.*

`status: research done, story selection next`

</div>

---

## 🔥 Why this exists
Across the developed world, community has thinned out. People are alone, distrustful, and fighting each other while the real problems go unaddressed. The old systems are tired, new seeds have already sprouted, and the next generation should not be made weaker by the screens that made many of us duller. **Hard times make hard people, and the cycle turns.** We have forgotten our heroes. This show remembers them.

It is made for **anyone**, not only Sikhs. A viewer in Tokyo, Lagos or Texas should feel: *these were people like me, in a hard place, who chose each other.*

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

Out of scope for now: the Anglo-Sikh Wars and the 1839–49 collapse. The 60-second timeline: [story/TIMELINE.md](story/TIMELINE.md).

## 🎨 The look we are anchoring to
Accuracy comes from period pictures. Each image is labelled by when it was **made** (see [art/art.md](art/art.md)).

<table><tr>
<td width="33%"><img src="https://commons.wikimedia.org/wiki/Special:FilePath/Jassa_Singh_Ramgharia_with_sons.jpg?width=400"><br><sub>Jassa Singh Ramgarhia with sons. Late 1700s, attributed; check dating</sub></td>
<td width="33%"><img src="https://commons.wikimedia.org/wiki/Special:FilePath/%27Maharaja_Sansar_Chand_of_Kangra_Enjoys_Paintings_with_His_Courtiers%27_by_Purkhu_of_Kangra,_ca.1785%E2%80%9390.jpg?width=400"><br><sub>Sansar Chand's court at Kangra, c.1785–90. Period original</sub></td>
<td width="33%"><img src="https://commons.wikimedia.org/wiki/Special:FilePath/Painting_of_a_party_of_Sikhs,_Company_School,_ca.1817.jpg?width=400"><br><sub>A party of Sikhs, Company School, c.1817. A generation later: dress reference only</sub></td>
</tr></table>

## 🧭 Where things are

| Folder | What it is | Start here |
|---|---|---|
| `story/` | **The stories** (the most valuable output so far) | [explore.html](story/explore.html) | **The one window**: people, filters, story list and card reader together | Everything below, in one place | Machine-made, a search tool |
| `art/` | Reference images, art rules, style notes | [art/art.md](art/art.md) |
| `docs/` | How the sources, search and extraction work | [docs/SOURCES.md](docs/SOURCES.md) |
| `history/` | Source triage, status, what was skipped and why | [history/status.md](history/status.md) |
| `data/` | The knowledge base: books, OCR, translations, search index (git-ignored, local only) | [docs/SEARCH.md](docs/SEARCH.md) |
| `PLAN.md` | The phases and what comes next | [PLAN.md](PLAN.md) |

## 📖 The `story/` folder, and what is valuable in it

**One window for everything:** run `open story/explore.html`. Pick a person on the left (or search, or filter by how widely a story is told, year, kind, theme), the middle shows the matching stories in time order, and clicking a story opens its full card on the right. Click a name on a card to jump to that person. The intensity guide (0–3, rough, set by the model reading the pages) is only for planning kid-friendly episodes.

| Asset | What it is | Use it for | Trust |
|---|---|---|---|
| [explore.html](story/explore.html) | **The one window**: people, filters, story list and card reader together | Everything below, in one place | Machine-made, a search tool |
| [cards/](story/cards/) | **3,652 story cards** (`S-0001…`): TL;DR, time, place, characters, context, paragraph, where to read it (book, page, how to open), kid notes, visual hooks. `INDEX.csv` is the table. Ranked by how widely a story is told, so `S-0001` is the most-told | Reading a story; checking its source | Machine-written, **unchecked by a person**; 81% have a verified quote |
| [ALL-STORIES.csv](story/ALL-STORIES.csv) | The same 3,655 stories as a spreadsheet | Sorting and counting | Same |
| [CATALOG.md](story/CATALOG.md) | ~58 hand-picked stories (wacky, uniting, historic, ugly) with page citations | The shortlist to start from | Checked by hand against pages |
| [EUROPEANS.md](story/EUROPEANS.md) | Outsiders in the misl world: Thomas, Forster, Samru, Madec, Browne, with each claim in the owner's note verified or corrected | Outsider's-eye stories | **Hand-verified from pages** |
| [CHARACTERS.md](story/CHARACTERS.md) | Who is who, by side | Cast list | Hand-made |
| [TIMELINE.md](story/TIMELINE.md) | Banda to the empire, dated, sourced | Story order | Hand-made |
| [CANDIDATES.md](story/CANDIDATES.md) | Leads not yet verified | Finding more | Unverified |
| [stories.md](story/stories.md) | Rules for story work + the invented-elements log | Writing | n/a |

**How to trust a card:** each says how many books and independent traditions tell the story. One source only = a lead. Gian Singh and Bhangu count as one tradition (the first draws on the second). Cards from Persian or British sources show the opposition's view. Always open the cited page before you write the scene.

## 🔎 Search the knowledge base
About 30 books, 4 video transcripts and web pages, including English translations of Giani Gian Singh's four Punjabi volumes, sit in one local SQLite database (`data/index/search.db`). Guide: [docs/SEARCH.md](docs/SEARCH.md).

```bash
cd data
.venv/bin/python index/search.py "ala singh patiala" -n 5     # keyword search with page citations
.venv/bin/python index/search.py "sirhind" --src banda        # limit to one source
```
Citation format and trust tiers: [docs/SOURCES.md](docs/SOURCES.md). An MCP server is planned.

**New machine:** data folders are git-ignored (copyrighted books, large files), so a fresh clone has docs, stories and code but not the books. An `ANTHROPIC_API_KEY` in `.env` (ignored) is needed only to re-run extraction.

## 🔒 Repo
Private. Tracked: docs, `story/`, small scripts, plans. Ignored: books, OCR text, translations, database, `.env`, `.venv`.
