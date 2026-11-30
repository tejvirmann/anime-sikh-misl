# 🧭 Plan

Goal: turn scattered links into a **citable, fast-to-query knowledge base** (first used by Claude in this repo, later an MCP for the Sikh community), then use it to write and design the anime.

**Status:** Phases 0–2 done (YouTube captions pending). Phase 3+ start only when the owner says go.

## Core design: navigate, don't just retrieve
```
L0  MASTER-INDEX.md        every source + every era/event + every person/place → where they appear
L1  <source>/TOC.md        one source: chapter → section → page range, summary, entities, years
L2  <source>/pages/pNNNN.md   the text, one file per page (or timestamped video segment)
L3  ledger/events.csv      verified timeline; each row cites L2 pages
```
Answering = read L0 → open one L1 → read a few L2 pages → cite → cross-check L3. RAG (embeddings) is optional and comes after keyword search.

## Extraction method is chosen per source (not one tool for all)
| Source format | Method |
|---|---|
| Internet Archive item | Use its existing OCR text (`_djvu.txt` / `_text.pdf`), no OCR needed |
| PDF with a real text layer | `pdftotext -layout` / PyMuPDF, page by page |
| Scanned PDF (no text) | OCR (`ocrmypdf` / Tesseract), background job, spot-check names and dates |
| HTML pages (missionsikhism.org) | Fetch and convert to Markdown |
| YouTube | `yt-dlp` captions only, no video |
| **Punjabi / Gurmukhi PDFs** | Often legacy fonts that extract as gibberish. Test first; may need Gurmukhi OCR or be skipped |
A 1-page probe decides the method for each book before anything is bulk-processed.

---

## Phases

### Phase 0 — Setup ✅
- [x] Private repo `anime-sikh-misl`, README, PLAN, history.md, art.md
- [x] Commit rules: no AI attribution

### Phase 1 — Source discovery & triage by title ✅
- [x] Read SMS catalogue (361 PDFs) → `data/catalogue/sms_catalogue.csv` (local)
- [x] Buckets: **28 keep · 40 maybe · 5 art · 288 drop** → `history/sources.md`
- [x] Research extra sources (history and art) → `history.md`, `art.md`
- [x] Record art links

**Exit:** the owner approves the keep list and any additions.

### Phase 2 — Download & probe ✅ (captions pending)
- [x] Check site `robots.txt` / terms (both allow crawling)
- [x] Download the **keep** books one at a time into `data/raw/` (28 books, 452 MB)
- [x] Probe each: text layer? scan? Gurmukhi font problem? → `data/triage/triage.csv`
- [x] Fetch the 8 missionsikhism.org event pages (+ index) → `data/web/missionsikhism/`
- [x] Download audio of the 4 Madaan Maps videos (captions were blocked by YouTube HTTP 429, so we transcribe the audio instead, see Phase 3)
- [x] Try Internet Archive copies where the PDF is a scan (found Prinsep, Heath, Seetal; none for Narang, Sandhu)

**Exit:** every keep source has a known format and extraction method.

### Phase 2.1 — OCR and Punjabi books (added by owner)
Brings the 7 books Phase 3 could not read into the same page-level format.
- [x] English scans via macOS Vision OCR: Narang *History of Punjab*, Sandhu *Hari Singh Nalwa*, Heath *Sikh Army* (624 pp, ~23 min, no overheating). Printed page numbers not detected for these, cite PDF page
- [~] Punjabi books: *Anglo-Sikh Wars*, *Sham Singh Attariwala*, Gian Singh *Raj Khalsa*, *Shamsher Khalsa* (554 pp). Identify each book's problem (legacy font vs broken text layer), recover Unicode Gurmukhi
- [x] English translation of all 406 section titles of *Raj Khalsa* and *Shamsher Khalsa* → English TOCs in `data/index/books/`
- [ ] Full English translation: *Shamsher Khalsa*, *Raj Khalsa*, *Sham Singh Attariwala* (owner-approved). Blocked on better OCR: a pilot showed the first OCR dropped about a quarter of a page; re-running with a line-by-line fill method (~70 min)
- [ ] *Anglo-Sikh Wars* translation: lowest priority, English coverage exists elsewhere
- [ ] Quality check on a sample of every book; results shown to owner

**Exit:** 27 of 28 keep-books exist as page-level text (the 28th, the 14-page Banda excerpt, needs its full text found).

### Phase 3 — Extract to page-level text
- [x] Extract per method above → `data/text/<source>/pNNNN.md` (20 books, 6,300 pages). PDF page always kept; printed page number recorded only where detection was reliable (11 of 20 books)
- [ ] OCR scans in the background (needs `tesseract`: Heath's Archive PDF has no text layer, Narang, Sandhu)
- [x] Transcribe the 4 video audio files with Whisper medium.en (timestamps kept), ~75 min of audio, ~13 min compute, no overheating
- [x] Name-correction pass against the glossary (`data/glossary/names.tsv`); uncertain names flagged `[?]` → `data/video/REVIEW.md` (owner to check)
- [x] Clean transcripts → `data/video/segments` and 30–60 s `data/video/chunks` with `&t=` links (137 chunks)
- [~] Quality check: automated word-validity score for every book done; visual page-vs-text check done on 1 page (Gupta v4 p.300). Full 10-page-per-book check still open (owner inspection)
- [x] The 14-page Banda excerpt is a chapter of *Sikh History from Persian Sources*, which we already have in full, so it is covered
- [~] Punjabi books (4): handled in Phase 2.1 (OCR running)

**Exit:** all keep sources exist as searchable page files.

### Phase 4 — Structure: TOCs and indexes
- [x] (pilot, 23 books) Build each source's `TOC.md` (PDF outline or contents page; LLM only to write summaries and tag entities)
- [x] Build the **entity list** with spelling variants: 92 entities in `data/glossary/entities.tsv`
- [x] Generate `MASTER-INDEX.md` (by source, by era, by entity) → `data/index/`
- [ ] Local keyword scoring to rank Misl-relevant pages (no LLM)

**Exit:** a question can be answered by walking L0 → L1 → L2 in this chat.

### Phase 5 — Verify: the ledger
- [ ] Seed `events.csv` from missionsikhism's 8 events + Madaan Maps outline
- [ ] Each event backed by ≥ 2 sources with page/timestamp
- [ ] Label each: documented / traditional / disputed
- [ ] Flag video claims with no book support

**Exit:** a verified timeline 1708–1849.

### Phase 6 — Search layer
- [ ] SQLite FTS5 over pages and segments (names, variants)
- [ ] Evaluate: 20 test questions. If keyword search misses, add embeddings
- [ ] `cite()` helper returns "Book, ch., p."

### Phase 6.5 — Story extraction: read every page, build story cards (added by owner)
Full design: [docs/EXTRACTION-PLAN.md](docs/EXTRACTION-PLAN.md). Output is **story cards**, one per story, each with TL;DR, characters, time, context, a paragraph and the exact book and page. Scope: the misl period, 1708 to the 1820s.
- [x] **Stage 1. Read every page.** Sonnet, slim schema, 6,710 pages → 20,085 story mentions. Cost $37.45. Stored in `data/extract/pages/` (one JSON per page; git-ignored).
- [x] **Stage 2. Group and count.** Code grouped 15,695 story mentions; a Sonnet step merged fragments into 3,655 stories with counts of pages, books and independent traditions (`story/ALL-STORIES.csv`). Cost $4.59.
- [x] **Stage 3. Write the cards.** 3,652 of 3,655 stories have a card in `story/cards/` (index: `story/cards/INDEX.csv`); filter page: `story/browse.html`. Cost about $42 (first 300 about $8.80, the rest about $33).
- [ ] **Stage 4. Check.** Code checks quotes and page numbers; a human reads a sample of cards against the pages.

### Phase 7 — Maybes
- [ ] Check TOC of each of the 40 maybes (first pages only), score Misl relevance
- [ ] Owner reviews the unsure list → promote or drop
- [ ] Triage the extra research sources in `history.md`

### Phase 8 — Art store (can run parallel to 3–6)
- [ ] Decide licence rules per museum
- [ ] Download only items with clear licences; store links + metadata for the rest
- [ ] `images/`, `meta/*.json`, `index.csv`; tag by era, person, dress, weapon, place
- [ ] Reference boards by character and location
- [ ] Mark each as period original vs. later/modern

### Phase 9 — MCP server
Tools: `search` · `get_toc(source)` · `get_page(source, page)` · `timeline(from,to)` · `get_event(id)` · `find_entity(name)`.
- [ ] Citations on every answer; "not found" allowed
- [ ] Test with real questions from Sikh community members
- [ ] Decide public vs. private hosting; respect book licences (link out, don't republish)

### Phase 10 — Story development (uses the KB)
- [ ] Choose arcs and episode lessons
- [ ] Character bible (real people + composites), invented-elements log
- [ ] Scholar and SGPC review pass on sacred content
- [ ] Series bible → pilot script

### Phase 11 — Production & community (later)
- [ ] Pitch deck, voice cast outreach
- [ ] Premiere plan (gurdwaras, community venues)
- [ ] Funding / animation partner

---

## Principles
- Cite everything; no answer without a page or timestamp.
- Spend LLM tokens only after cheap local filtering.
- Raw files are never edited; derived files can be rebuilt by script.
- Respect licences; link rather than republish.
- Ask the owner before downloading, building or publishing.

## Risks
| Risk | Mitigation |
|---|---|
| Gurmukhi PDFs extract as gibberish | Probe first; use Internet Archive text or OCR; skip if unusable |
| OCR errors in names and dates | Spot-check, keep page references, variants list |
| Sources disagree | Ledger keeps all versions + evidence type |
| Copyright of books and art | Private use; link, don't republish |
| Modern art mistaken for period art | Tag every image original vs. later |
| Video claims wrong | Lowest trust; must match a book |
