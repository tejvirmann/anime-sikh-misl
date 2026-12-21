# Research

Everything about what really happened. Nothing here is the anime itself; that is in [../anime/](../anime/README.md).

| Folder | What it holds |
|---|---|
| [findings/](findings/) | What we learned: `cards/` (3,652 story cards), `explore.html`, catalog, timeline, characters, outsiders, `lessons/`, `deep-dives/` |
| [data/](data/) | The machine room: source books, OCR text, translations, search index, build scripts. Local only (git-ignored except code) |
| [other/](other/) | Plans, how the pipeline works (`docs/`), source triage and status (`history/`), scholar notes, scratch, one video |

**Run scripts from this folder.** Scripts find the cards at `findings/cards` and the API key at `research/.env`.

```bash
cd research
python3 data/index/search.py "kapur singh" -n 5
python3 data/index/build_browse.py       # rebuilds findings/explore.html
```

Old paths seen in the cards (such as `data/translation/…`) mean `research/data/translation/…`.
