# 🔎 Search, database and API guide

How to find things in the knowledge base, how it is built, and how to use it. The [README](../README.md) is the starting point; this file is the detail.

> **There is no web server or HTTP endpoint yet.** Today the "API" is a command-line tool and two Python functions that read a local SQLite file. An MCP server (so other people can search it) is planned but not built; see [Future: MCP](#future-mcp-server).

## 1. How it fits together

```mermaid
flowchart TD
    A["Raw sources: PDFs, web pages, YouTube"] --> B["Extract text: PDF text layer, Apple Vision OCR for English, Tesseract OCR for Punjabi, Whisper for video"]
    B --> C["research/data/text/SOURCE/pNNNN.md - one file per page"]
    C --> D["text-clean - cleaned copy used for search"]
    C --> E["Claude Sonnet 5.5 batch translation of the 4 Gian Singh Punjabi books"]
    E --> F["research/data/translation/BOOK/pNNNN.md"]
    D --> G[("research/data/index/search.db - SQLite FTS5")]
    F --> G
    V["Video transcript chunks"] --> G
    W["Web pages"] --> G
    G --> H["search.py command line"]
    G --> I["cite.py: search, cite, get_page"]
    G --> J["maps: names and years to pages"]
    G --> K["events.csv: 50-event ledger"]
    L["MASTER-INDEX, per-book TOC and CONTENTS"] -. navigate .-> C
    H --> U(["You"])
    I --> U
    J --> U
    K --> U
    L --> U
    G -. future .-> M["MCP server"]
```

**Navigation levels** (start at the top, open only what you need, which keeps token use low):

| Level | File | Use |
|---|---|---|
| L0 | `research/data/index/MASTER-INDEX.md` | list of every source and its reliability |
| L1 | `research/data/index/books/<source>/TOC.md` and `CONTENTS.md` | chapters (auto-detected, and the book's own printed contents) |
| L2 | `research/data/text/<source>/pNNNN.md` (or `research/data/translation/<book>/pNNNN.md`) | the page text |
| L3 | `research/data/index/events.csv` | 50 events with how many sources mention each |

## 2. The database

One file: `research/data/index/search.db` (SQLite, FTS5 full-text, porter stemming). It is rebuilt from the page files, so it can be deleted and regenerated. It holds **7,672 documents**.

Table `docs`:

| Column | Meaning |
|---|---|
| `src` | source id (a book folder name, a video part, or `missionsikhism`) |
| `loc` | `pdf p.N` for books, `hh:mm:ss` for video, a page name for web |
| `kind` | `book`, `video` or `web` |
| `text` | the page or chunk text |

Rebuild after adding sources: `cd data && .venv/bin/python index/build_search.py` (also regenerates `index/maps/`).

**Inspect it:**
```bash
cd data
sqlite3 index/search.db ".schema docs"
sqlite3 index/search.db "select kind, count(*) from docs group by kind;"
sqlite3 index/search.db "select src, count(*) from docs group by src order by 2 desc;"
sqlite3 index/search.db "select text from docs where src like 'raj-khalsa-part2%' and loc='pdf p.21';"
sqlite3 index/search.db "select src, loc from docs where docs match '\"nawab kapur singh\"' limit 10;"
```

## 3. Searching

**Command line** (run from `research/data/`):
```bash
.venv/bin/python index/search.py "ala singh patiala" -n 10
.venv/bin/python index/search.py "sirhind" --src banda        # only sources whose id contains "banda"
.venv/bin/python index/search.py '"nawab kapur singh" OR "jassa singh ahluwalia"'
```
Query syntax: plain words are AND-ed; `OR`, `"exact phrase"`, `word*` prefix and `NEAR(a b, 5)` work. Stemming means "fought" also finds "fight". Output is source, page and a snippet with matches in `[brackets]`.

**Python** (the closest thing to an API; from `research/data/index/cite.py`):
```python
import sys; sys.path.insert(0, "index"); import cite
rows = cite.search("nawab kapur singh", n=5, src="shamsher")   # [(src, loc, kind, snippet), ...]
cite.cite(rows[0][0], rows[0][1])                              # "Shamsher Khalsa Part2 ..., pdf p.22"
cite.get_page(rows[0][0], rows[0][1])                          # full page text
```
Always cite with `cite()`, so every claim carries a source and page.

**Maps** (`research/data/index/maps/<source>.md`): for each source, which pages mention each of ~92 named people/places, and which years appear. Use these to jump straight to the pages about a person.

**Cross-checking a story:** search it, then count the distinct `src` values in the results. `events.csv` does this for 50 key events: `book_sources` is how many sources mention it, and the label is `documented`, `traditional` or `disputed`. The labels come from keyword matches, not human reading; the Gian Singh and Bhangu books are counted as traditional, not independent.

## 4. What is in the database

| `a-history-of-the-sikhs-volume-1-1469-1839-khushwant-singh` | book | 448 pages |
| `a-history-of-the-sikhs-volume-2-1839-2004-khushwant-singh` | book | 558 pages |
| `a-short-history-of-the-sikhs-volume-one-1469-1765-teja-singh-ganda-singh` | book | 209 pages |
| `brief-history-of-the-sikh-misls-sikh-missionary-college-regd-ludhiana` | book | 28 pages |
| `cunninghams-history-of-the-sikhs-joseph-davey-cunningham` | book | 458 pages |
| `general-hari-singh-nalwa-autar-singh-sandhu` | book | 155 pages |
| `history-of-punjab-1500-1858-kirpal-singh-narang` | book | 418 pages |
| `history-of-the-sikhs-evolution-of-sikh-confederacies-1707-69-volume-2-hari-ram-gupta` | book | 394 pages |
| `history-of-the-sikhs-sikh-domination-of-the-mughal-empire-1764-1803-volume-3-hari-ram-gupta` | book | 423 pages |
| `history-of-the-sikhs-the-sikh-commonwealth-or-rise-and-fall-of-sikh-misls-volume-4-hari-ram-gupta` | book | 580 pages |
| `history-of-the-sikhs-the-sikh-lion-of-lahore-maharaja-ranjit-singh-1799-1839-volume-5-hari-ram-gupta` | book | 635 pages |
| `life-and-accomplishments-of-sardar-hari-singh-nalwa-marshal-of-the-khalsa-gurbachan-singh-nayyar` | book | 87 pages |
| `life-of-banda-singh-bahadur-based-on-comptempory-and-original-records-ganda-singh` | book | 191 pages |
| `origin-of-the-sikh-power-in-the-punjab-and-political-life-of-muha-raja-runjeet-singh-henry-t-prinsep` | book | 262 pages |
| `raj-khalsa-part1-misls-ranjit-singh-gian-singh-en` | book | 243 pages |
| `raj-khalsa-part2-phulkian-states-gian-singh-en` | book | 182 pages |
| `sardar-jassa-singh-ahluwalia-ganda-singh` | book | 247 pages |
| `shamsher-khalsa-part1-banda-gian-singh-en` | book | 80 pages |
| `shamsher-khalsa-part2-after-banda-gian-singh-en` | book | 97 pages |
| `sikh-history-from-persian-sources-jagtar-singh-grewal-irfan-habib` | book | 238 pages |
| `sri-gur-panth-prakash-volume-2-history-of-the-khalsa-panth-rattan-singh-bhangoo-translation-kulwant-singh` | book | 840 pages |
| `the-khalsa-generals-gurbaksh-singh` | book | 88 pages |
| `the-sikh-army-1799-1849-ian-heath` | book | 51 pages |
| `the-sikh-empire-and-maharaja-ranjeet-singh-sohan-singh-seetal` | book | 172 pages |
| `the-sikh-martyrs-shaheeds-part-i-upto-1762-sawan-singh` | book | 95 pages |
| `the-sikh-martyrs-shaheeds-part-ii-1763-1947-sawan-singh` | book | 60 pages |
| `the-sikhs-of-the-punjab-jagtar-singh-grewal` | book | 287 pages |
| `part1-eBoVfQtrRuw` | video | 15 transcript chunks |
| `part2-NNATvwefGYo` | video | 20 transcript chunks |
| `part3-YzyKCDuGqhI` | video | 43 transcript chunks |
| `part4-WC98RZDtxNk` | video | 59 transcript chunks |
| `missionsikhism` | web | 9 web pages |

Also on disk but **not** in the search index: the original PDFs (`research/data/raw/`), the Punjabi OCR text of the Gian Singh books (`research/data/text/*_pa`), Bhangu's English volume 2 is indexed but Volume 1 (Guru period) and later volumes are not held, and the art references (see [anime/art/art.md](../../../anime/art/art.md)).

## 5. Data layout

| Folder (under `research/data/`) | Contents |
|---|---|
| `raw/` | downloaded PDFs and source files |
| `text/` | per-page extracted or OCR text |
| `text-clean/` | cleaned copy used for the search index |
| `translation/` | English translations of the 4 Gian Singh books, plus the translation scripts |
| `index/` | `search.db`, `search.py`, `cite.py`, `build_search.py`, MASTER-INDEX, per-book TOC/CONTENTS, maps, events.csv |
| `glossary/` | canonical names and spelling fixes (`entities.tsv`, `names.tsv`) |
| `video/`, `web/`, `text-web/` | transcripts and web captures |
| `catalogue/`, `triage/` | source lists and early triage |

**Limits to know:** OCR and machine translation have errors (`[unclear]` marks uncertain words); the ledger labels are keyword-based; search finds words, not meaning, so try spelling variants (Kapur/Kapoor, Jassa/Jassa Singh).

## Future: MCP server

Planned, not built. It would wrap the same three functions as tools: `search(query, src?, n?)`, `get_page(src, loc)`, and `toc(src)`, plus a resource for MASTER-INDEX, so a Sikh researcher can ask an AI assistant and get cited pages back. Embeddings (meaning-based search) are only worth adding if keyword search proves too weak.
