# 📦 Content status: what we have and what we are waiting on

_Updated by hand at each phase. Local data lives in `research/data/` (git-ignored); this file is the record._

## ✅ Ready: page-level text (Phase 3 output)

23 books, 6,924 pages. Folder: `research/data/text/<id>/pNNNN.md`.

| Book id | Pages | How extracted |
|---|---:|---|
| a-history-of-the-sikhs-volume-1-1469-1839-khushwant-singh | 448 | text layer |
| a-history-of-the-sikhs-volume-2-1839-2004-khushwant-singh | 558 | text layer |
| a-short-history-of-the-sikhs-volume-one-1469-1765-teja-singh-ganda-singh | 209 | text layer |
| brief-history-of-the-sikh-misls-sikh-missionary-college-regd-ludhiana | 28 | text layer |
| cunninghams-history-of-the-sikhs-joseph-davey-cunningham | 458 | text layer |
| general-hari-singh-nalwa-autar-singh-sandhu | 155 | OCR |
| history-of-punjab-1500-1858-kirpal-singh-narang | 418 | OCR |
| history-of-the-sikhs-evolution-of-sikh-confederacies-1707-69-volume-2-hari-ram-g | 394 | text layer |
| history-of-the-sikhs-sikh-domination-of-the-mughal-empire-1764-1803-volume-3-har | 423 | text layer |
| history-of-the-sikhs-the-sikh-commonwealth-or-rise-and-fall-of-sikh-misls-volume | 580 | text layer |
| history-of-the-sikhs-the-sikh-lion-of-lahore-maharaja-ranjit-singh-1799-1839-vol | 635 | text layer |
| life-and-accomplishments-of-sardar-hari-singh-nalwa-marshal-of-the-khalsa-gurbac | 87 | text layer |
| life-of-banda-singh-bahadur-based-on-comptempory-and-original-records-ganda-sing | 191 | text layer |
| origin-of-the-sikh-power-in-the-punjab-and-political-life-of-muha-raja-runjeet-s | 262 | Archive OCR text |
| sardar-jassa-singh-ahluwalia-ganda-singh | 247 | text layer |
| sikh-history-from-persian-sources-jagtar-singh-grewal-irfan-habib | 238 | text layer |
| sri-gur-panth-prakash-volume-2-history-of-the-khalsa-panth-rattan-singh-bhangoo- | 840 | text layer |
| the-khalsa-generals-gurbaksh-singh | 88 | text layer |
| the-sikh-army-1799-1849-ian-heath | 51 | OCR |
| the-sikh-empire-and-maharaja-ranjeet-singh-sohan-singh-seetal | 172 | Archive OCR text |
| the-sikh-martyrs-shaheeds-part-i-upto-1762-sawan-singh | 95 | text layer |
| the-sikh-martyrs-shaheeds-part-ii-1763-1947-sawan-singh | 60 | text layer |
| the-sikhs-of-the-punjab-jagtar-singh-grewal | 287 | text layer |

## ✅ Ready: videos (Madaan Maps)

4 videos, ~75 min, transcribed locally with Whisper medium.en. 137 timestamped chunks in `research/data/video/chunks/`. Names corrected with `research/data/glossary/names.tsv`; 16 uncertain spots listed in `research/data/video/REVIEW.md` (owner review pending).

## ✅ Downloaded, not yet converted

missionsikhism.org: the Misl-period index plus 8 event pages, raw HTML in `research/data/web/missionsikhism/` (to convert to text in Phase 3).

## ⏳ Waiting on

| Book id | Status |
|---|---|
| anglo-sikh-wars-karnail-singh | Punjabi: OCR running (union method), then English translation |
| banda-bahadurs-rebellion-1710-16-sikh-history-from-persian-sources-muhammad-hadi | only a 14-page excerpt; need full text |
| raj-khalsa-rise-of-the-sikh-missals-and-the-sikh-raj-by-maharaja-ranjit-singh-gi | Punjabi: OCR running (union method), then English translation |
| sardar-sham-singh-attariwala-ganda-singh | Punjabi: OCR running (union method), then English translation |
| shamsher-khalsa-oppression-on-sikhs-after-baba-banda-singh-bahadur-giani-gian-si | Punjabi: OCR running (union method), then English translation |

Also pending: English translation of the 4 Punjabi books (cost to be agreed), and the 14-page Banda book.

## ➖ Not started on purpose

- 40 "maybe" books (Phase 7), extra research sources (Phase 7), art images (Phase 8).


## 🗂️ Phase 4 outputs (local, `research/data/index/`)
- `MASTER-INDEX.md`: sources, by-era, by-entity tables.
- `books/<id>/TOC.md` for 23 books; `research/other/videos/<video>/TOC.md` for 4 videos.
- Chapter TOCs: Gupta Vol. 4 **verified** against its printed Contents page (23 of 23 chapters, with summaries). 11 books auto-detected, not yet verified. 4 books flagged UNRELIABLE (Hari Singh Nalwa by Nayyar, Prinsep, Jassa Singh Ahluwalia, Seetal). 7 books have no chapter headings detected and need a manual TOC from their Contents page (Khushwant Vol. 2, Teja Singh & Ganda Singh, Misls brief history, Persian Sources, Bhangu, Heath, the two Martyrs books).
- Known weakness: some source text has its own OCR noise (e.g. "couutry"), so exact-word search can miss; the entity patterns tolerate common variants.

## 🧹 Text cleaning (search layer only)
`research/data/text-clean/` is a shadow copy of the 23 books with obvious OCR slips fixed (e.g. "couutry" to "country") and hyphenated line breaks rejoined: 1,517 word fixes across 6,924 pages. Rules: only rare, non-dictionary, lowercase words with a single near-match very common word; names are never touched. In a 40-word sample about 36 were right, so **originals stay the source of truth and citations always point to `research/data/text/`**.

## 🇮🇳 Punjabi books (what they are)
- *Raj Khalsa* (Gian Singh, part 1), 243 pp, 254 numbered sections: the misls (Bhangi first) through Ranjit Singh's conquests, Sada Kaur, the Maharaja's court.
- *Shamsher Khalsa* (Gian Singh, part 2), 97 pp, 148 numbered sections: persecution after Banda, Bhai Mani Singh's martyrdom, Nadir Shah, Vadda Ghallughara, Abdali's raids.
- *Sardar Sham Singh Attariwala* (Ganda Singh), 146 pp: biography of the hero of Sobraon (1846).
- *Anglo-Sikh Wars* (Karnail Singh), 68 pp: Punjabi account of the wars; English coverage exists elsewhere.

## 🔁 Punjabi OCR re-run (method fix)
A pilot translation check against a real page image showed the first Punjabi OCR was dropping up to ~25% of a page (whole lines, even a whole paragraph). Cause: Tesseract returns nothing for a line image with no white margin and discards lines it is unsure of. Fix: whole-page 3-variant union **plus** a line-by-line pass (with a white border) that fills any line the page pass dropped. Re-running all four books (~70 min). Do not translate from the earlier OCR.

## 🌐 Translations (local, `research/data/translation/`)
- Section titles: 406 translated (150 *Shamsher Khalsa*, 256 *Raj Khalsa*) with source tags. English TOCs: `research/data/index/books/<id>/TOC.md`.
- Full-text translation: not started (waiting on the OCR re-run).

## ✍️ Translation progress (story-first)
Scope chosen by owner: translate only the sections behind the story seeds, not every page.
- *Shamsher Khalsa* (`research/data/translation/shamsher-khalsa/seeds.md`): done §19, §22, §23, §32, §36, §40, §113. To do: §47-49 (Taru Singh), §54 (Mehtab Singh), §66, §86, §115-118, §121, §124-125, §146.
- *Raj Khalsa*: waiting on OCR re-run. Seeds: §3-33, §41-42, §81, §111-112, §148, §151, §205-206, the five battles (pp.176-190), p.224, p.241.
- *Sham Singh Attariwala*: waiting on OCR re-run. Sobraon chapters first.

## 🗂️ Phase 4 update (29 Nov 2026)
- Chapter TOCs checked against printed Contents pages: **Gupta Vols 2, 3, 4, 5** (Vol. 4 fully; Vols 2, 3, 5 first 8 chapters match at a steady page offset). Gupta Vol. 5 gap-filled (chapters 1, 5, 8 were garbled by OCR; now 34 chapters).
- Still to check: Khushwant Vol. 1, Cunningham, Grewal, Narang, Banda biography, Sandhu, Khalsa Generals (auto-detected); fix 4 unreliable; manual TOCs for 7 books with none.

## ✅ Phase 3 closed / Phase 4 update (29 Nov 2026, later)
- **Phase 3 done:** Punjabi OCR finished for *Shamsher Khalsa* and *Raj Khalsa* (Anglo-Sikh Wars deliberately skipped). Video names reviewed by owner; the owner's `sikh_misl_period_naming_corrections.md` applied to the glossary (Mahan→Maha Singh, Padi states→Phulkian states; Singhpuria kept as-is, Abdali/Durrani both valid) and the transcripts re-chunked.
- **Phase 4:** 18 of 25 indexed books now carry `CONTENTS.md` (the book's own printed Contents pages, verbatim) linked from their TOC — this covers the books whose chapter detection failed (Khushwant Vol. 2, Teja Singh, Persian Sources, Bhangu, Heath, Martyrs I). Punjabi books use translated section titles. Still without a printed Contents page: Brief History of Misls, Cunningham, Jassa Singh, Khalsa Generals, Martyrs II.
- Remaining before Phase 5: chapter summaries beyond Gupta Vol. 4 (optional, can be done inside Phase 5 as events are extracted).

## ✅ Phase 4 closed (29 Nov 2026)
Closed with known limits: 3 of the 4 unreliable auto-TOCs (Nayyar, Prinsep, Seetal) now point to the printed `CONTENTS.md` as authoritative; Jassa Singh Ahluwalia keeps its 7 detected chapters (no printed contents). Chapter summaries only for Gupta Vol. 4 — skipped for the rest to save effort; Phase 5 cites by page, so not blocking.

## ⏭️ Skipped / deferred (revisit later)
**Phase 4**
- Chapter summaries for all books except Gupta Vol. 4 (incl. Gupta Vols 2, 3, 5, Bhangu, Khushwant, Cunningham, etc.).
- Chapter lists for books with no printed Contents: *Brief History of Misls*, Cunningham, Jassa Singh Ahluwalia (only 7 auto-detected chapters), *Khalsa Generals*, Martyrs Part II.
- Auto-detected TOCs for Nayyar, Prinsep, Seetal left incomplete (printed `CONTENTS.md` used instead, not merged into the TOC).
- Punjabi books: only translated section titles in the index, no chapter summaries; Sham Singh Attariwala chapter structure not built.
**Phase 3 / earlier**
- *Anglo-Sikh Wars* (Punjabi) not OCR'd.
- Video naming corrections not checked against the audio at each timestamp.
- Visual spot-check of the final Punjabi OCR not done.
- Story-first translation incomplete (Shamsher Khalsa §47–49, §54, §66, §86, §115–118, §121, §124–125, §146; Raj Khalsa §3–33 etc.; Sham Singh Sobraon chapters).
- 2 Commons detail-image links (Jai Singh Kanhaiya, Tara Singh Ghaiba) still need a retry.
- 5 "maybe" books and extra research sources (Phase 7) not started.

## 🔎 Search + maps (built 29 Nov 2026; local in `research/data/index/`)
- `python3 research/data/index/search.py "bota singh" -n 10 [--src bhangu]` — SQLite FTS5 over all book pages, 4 video chunks and 8 web pages (7,070 docs; AND/OR/phrase supported). Returns source, PDF page / timestamp, snippet.
- `research/data/index/maps/<source>.md` — per source: name → pages list (from the 92-entity glossary) and year (1700–1849) → pages list. 28 files.
- Caveats: pages are PDF pages (printed numbers differ); Punjabi books are searchable only by Gurmukhi/titles; entity map misses names not in the glossary. This pulls Phase 6's core forward; Phase 6 still needs the 20-question test and `cite()`.

## ✅ Phase 5 + 6 first pass (29 Nov 2026) — token-light, script-driven
- **Phase 6:** `research/data/index/cite.py` (`search()`, `cite()` → "Source, pdf p.N / hh:mm:ss"). 20-question test: 20/20 return hits. **Caveat:** this proves a hit exists, not that the top hit is the right one; top-hit relevance not hand-checked. Embeddings not added (no evidence they are needed yet).
- **Phase 5:** `research/data/index/events.csv` — 50 events 1708–1849, built by script from keyword queries (`events_seed.tsv` in scratchpad; dates and event wording from general knowledge, citations from search). Label rule: **documented** = ≥2 non-traditional books hit (44); **traditional** = hits only from Bhangu/Gian Singh/videos/martyr books (4); **unsupported** = no hit (2).
- **Not yet verified:** the label means "keywords co-occur in ≥2 books", NOT "a human/Claude read the passage and it confirms the event". Treat as a lead list. "Disputed" label not assigned yet. Weak rows to fix: Tara Singh Wan 1726, Gujrat 1849 (no hits; likely spelling variants), Kup 1762, Chappar Chiri, 1733 nawabship, Abdali Diwali 1762.
- Video-vs-book flagging: events found only in videos get "traditional/unsupported".

### Phase 5/6 follow-up
- Fixed the 6 weak queries (spelling variants). Now 49 documented-by-keyword, 1 disputed (Vadda Ghallughara — casualty figures vary).
- Read top snippets for 9 story-relevant events: 6 support the event (Mani Singh 1738, Massa Ranghar 1739, Taru Singh 1745, Sirhind 1764, Delhi/Red Fort 1783, Jassa Singh's death 1783). 4 are WEAK and need a better page: Tara Singh Wan 1726, Baba Deep Singh 1757, women rescue 1761, Hari Singh Nalwa's death at Jamrud 1837. `events.csv` has a `review` column recording this.
- The remaining ~40 events: keyword-labelled only, not read. Verify when an episode uses one.

## Gian Singh translations + phases 3-6 refresh (2026-11-29)
- All four Gian Singh *Twarikh Guru Khalsa* PDFs are now OCRed and machine-translated to English (Claude Sonnet 5.5, batch API): Shamsher Khalsa Pt 1 (Banda, 80 pp), Pt 2 (after Banda, 97 pp), Raj Khalsa Pt 1 (misls and Ranjit Singh, 243 pp), Pt 2 (Phulkian states, 182 pp). Output in research/data/translation/<dir>/pNNNN.md; old OCR-text versions of repaired pages in <dir>/_ocr_version/.
- Lessons from batch 1 applied to batch 2: (1) OCR "union" left one giant duplicate line (~400 words) on most Raj Khalsa pages; batch 2 drops duplicate lines over 100 words; (2) pages with English quotations (garbled by Punjabi OCR) are translated from the page image instead (research/data/translation/imgtr.py). Batch 1 repaired: Raj Khalsa pp 1,2,4,17,79,124,136,147 and Shamsher Pt 2 p 1.
- Known limits: [unclear] flags (about 3 per page); genealogy-table pages (e.g. Raj Khalsa Pt 2 pp 74, 130) are flattened by OCR and best read from the PDF image; not read by a Punjabi reader.
- Search index rebuilt (research/data/index/build_search.py, 7,672 docs, includes the 4 English translations); per-book TOC.md for each; MASTER-INDEX section 1b; name/year maps; events.csv refreshed against the new sources (Gian Singh books count as traditional, not independent). Review column and disputed row preserved.
- Spend: about $10.3 API credit in total (tests $1.27, batch 1 $5.56, batch 2 $3.01, image-route pages about $0.4).

## Slice-of-life, accuracy and character-list pass (2026-12-12)
- New: anime/world/SLICE-OF-LIFE.md, anime/characters/NON-MISL-CHARACTERS.md, anime/art/accuracy/ (README, DIALOGUE-AND-LANGUAGE, DRESS-AND-LOOK, MUSIC-AND-SOUND). anime/bible/pitch.md reformatted with an accuracy table; anime/world/18th_century_punjab_story_guide.md cleaned (original in research/other/history/).
- Skipped / unverified: harkara corps in Sikh service; dhadi tradition date; kachi garhi tunnels; Khalsa Bole word list and date ("Gajja Singh", onion = silver); Banjara and Labana before 1799; Bulleh Shah dates; Nihang dress before 1799; no card yet for village life (Gupta vol. 2 pp.270-290).

## Folder restructure (2026-12-12)
- Split into `research/` (findings, data, other) and `anime/` (bible, storylines, characters, world, scripts, art). `story/`, `art/`, `docs/`, `history/`, `notes/`, `videos/`, `PLAN.md` and `data/` moved. `.env` now at `research/.env`.
- Scripts in `research/data/index` patched (`story/` is now `findings/`); run them from `research/`. Moodboard moved whole (`anime/art/sikh-misl-anime.mb` beside `content/`), all 11 moodboard items resolve.
- Card text still cites old paths like `data/translation/...`; read these as `research/data/...`. Not rewritten (3,652 files).
- Nothing committed. `.gitignore` rewritten for the new paths.
