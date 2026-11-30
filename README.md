<div align="center">

# ⚔️ Anime Sikh Misl

**A kids-friendly, high-quality anime about the Sikh Misl period (1708–1849)** <br>
*Scattered warriors → a confederacy → a kingdom.*

`status: research & planning`

</div>

---

## 🎯 Vision
A character-driven anime in the spirit of *Avatar: The Last Airbender* and *Kingdom*. Heroes grow, and every episode carries one clear lesson, in the tradition of sakhis. Theme (shown, never preached): **people who were separated found strength by coming together.**

**Goals:** reconnect Sikh and Punjabi youth with their history · earn trust of scholars and institutions (e.g. SGPC) · premiere at gurdwaras across the US · well-known Sikh voice cast.

## 🗺️ Story arcs (draft)
| Arc | Years |
|---|---|
| Survival | 1716–1748 |
| Coming together (Dal Khalsa) | 1748–1765 |
| The Confederacy | 1765–1799 |
| Rise of Ranjit Singh | 1780–1801 |
| The Empire | 1801–1839 |
| The Fall | 1839–1849 |

> Historical fiction: real events are the spine, inner lives fill the gaps.

## 📂 Directions

| | Doc | What's inside |
|---|---|---|
| 🧭 **Plan** | [PLAN.md](PLAN.md) | Phases, data structure (TOC hierarchy), MCP roadmap |
| 📜 **History** | [history/history.md](history/history.md) | Sources, triage pipeline, transcripts, timeline ledger, search design |
| 📚 **Books** | [history/sources.md](history/sources.md) | The 28 books we're using, plus maybes |
| 📖 **Stories** | [story/stories.md](story/stories.md) | Episode seeds, themes, characters, with source pointers |
| 🎨 **Art** | [art/art.md](art/art.md) | Reference sources, image store, metadata, style notes |
| 📖 **Stories, timeline, characters** | [story/CATALOG.md](story/CATALOG.md) | Every story and account with a TL;DR and page citations, plus [timeline](story/TIMELINE.md) and [characters](story/CHARACTERS.md) |
| 📚 **Sources and how to cite** | [docs/SOURCES.md](docs/SOURCES.md) | Every source, its trust level, and the citation format (`SK2 p.29`) |
| 🔎 **Search & database** | [docs/SEARCH.md](docs/SEARCH.md) | How the search works, the database, how to query it, the diagram, and every source in it |
| ✅ **Status** | [history/status.md](history/status.md) | What is done, what was skipped and why, known limits |

## 🔎 Search the knowledge base
Everything we collected (about 30 books, video transcripts, web pages, and English translations of Giani Gian Singh's four Punjabi volumes) is in one local SQLite database, `data/index/search.db`. Full guide, diagram and source list: **[docs/SEARCH.md](docs/SEARCH.md)**.

```bash
cd data
.venv/bin/python index/search.py "ala singh patiala" -n 5          # keyword search with page citations
.venv/bin/python index/search.py "sirhind" --src banda             # limit to one source
sqlite3 index/search.db "select src, count(*) from docs group by src order by 2 desc;"   # inspect the db
```
Start browsing at `data/index/MASTER-INDEX.md` (every source, then its TOC, then the page). There is no web endpoint yet; the "API" is the CLI plus `data/index/cite.py` (`search`, `cite`, `get_page`). An MCP server is planned.

**Setup on a new machine:** the data folders are git-ignored (copyrighted books, large files), so a fresh clone has the docs and code but not the data. Put an `ANTHROPIC_API_KEY` in `.env` (also ignored) only if you re-run translation.

## 🔒 Repo
Private. Tracked: the README, the plan, the direction docs (history, stories, art, search guide, status) and the small scripts that build and query the index. Everything else, including all books, OCR text, translations, the database, `.env` and `.venv`, is git-ignored.
