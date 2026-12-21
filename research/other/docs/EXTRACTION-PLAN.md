# Plan: reading every page and building story cards

**Goal:** an accurate snapshot of every story in the misl period (Banda 1708 to the empire's founding and the misls' absorption), so we can choose stories for the anime. Each story gets one **story card**: a TL;DR, the characters, the time, the basic context, one accurate paragraph, and exactly where the full story is. Counts (how often and in how many books each story appears) are computed by code, not guessed.

Status: **Stage 1 done** (6,710 pages read, $37.45). Stages 2–4 in progress. Stage 1 output is raw page records, **not** cards; the cards come from Stage 3. Code: [research/data/index/extract.py](../data/index/extract.py). Pilot outputs: `research/data/extract/test/` (git-ignored).

## The story card (the final product)
```
id            S-0042
title         The sheep that crossed the Indus
tldr          One line: what happens.
time          date as written · estimated year (CE) · period (e.g. "Ranjit Singh, Peshawar campaign")
place         where it happens
characters    name · role in this story · side (sikh / mughal / afghan / hindu / british / ...)
context       2–3 sentences: what led up to it, why it matters
paragraph     one accurate paragraph retelling it, using only what the sources say
how_told      documented | traditional | legend/rumour | hostile source   (+ the hedge words, e.g. "It is said that")
agreement     where sources agree, where they differ (dates, numbers, who did it)
counts        pages · books · independent traditions · earliest and latest source   (computed by code)
locations     one line per source, best telling first, each with:
              book title · author · year · trust tier · PDF page(s) · chapter or section number ·
              the opening words of the passage · whether it is the full telling or a mention ·
              where to open it (the PDF, the page text file, and the search command)
kid_notes     violence 0–3, mature themes, adaptable? 
tags          unity · humor · betrayal · women · courage ...
quote         one short verbatim line, checked by code against the page
visual_hooks  objects, clothing, scenery, animals (for the art store)
status        unchecked | checked-by-reading | scholar-reviewed
```

### Example card (built from the real pilot output on RK1 p.109)
```
title         The sheep that crossed the flooded river
tldr          A soldier's sheep, with a pot of ghee round its neck, crosses a flooded river
              beside the Maharaja, who is so pleased that he gives it a daily allowance.
time          not dated on this page · Ranjit Singh's Peshawar campaign (the page follows the battle with Muhammad Azim Khan)
place         a river in flood (probably the Attock/Indus crossing; the page does not name it, the previous page does)
characters    Maharaja Ranjit Singh (the ruler who crosses and rewards the sheep, sikh)
              an unnamed soldier (owner of the sheep, sikh)
context       The army crosses a river in full flood on foot, which Gian Singh calls a marvel of
              Waheguru and the Maharaja's good fortune; the sheep episode is told as a small
              incident of that crossing.
paragraph     (written only from the page) With the river in flood and flowing with even greater
              force, the Maharaja crosses on foot. Alongside him a soldier's sheep, with a pot
              of ghee tied round its neck, also crosses. The Maharaja notices it, is pleased,
              and fixes a daily allowance for it.
how_told      traditional · "It is said that"
agreement     only one source so far
counts        1 page · 1 book · 1 tradition
locations     FULL TELLING
              Book:     Raj Khalsa (Part One), English machine translation of Twarikh Guru Khalsa
              Author:   Giani Gian Singh, 1892 · traditional chronicle
              Where:    PDF p.109 · section after §195 (Peshawar campaign) · starts mid-passage;
                        the river crossing begins on p.108
              Opens:    "...at the time when the river was in flood and flowing with even greater force..."
              Open it:  research/data/translation/raj-khalsa/p0109.md · Punjabi original: research/data/raw/raj-khalsa-rise-of-the-sikh-missals-and-the-sikh-raj-by-maharaja-ranjit-singh-giani-gian-singh_pa (PDF p.109)
                        python index/search.py "sheep ghee river" --src raj-khalsa-part1
              ALSO TOLD IN: none found yet
kid_notes     violence 0; fully suitable
tags          humor · mercy
quote         "a sheep belonging to a soldier, with a pot of ghee tied around its neck, also crossed the river"
visual_hooks  flooded river · sheep with ghee pot · Maharaja on foot in the water · soldiers
```

## How we get there: four stages

**Stage 1. Read every page (cheap, wide).** Each page of the in-scope books is sent once to a model, which returns the story units on that page as JSON: title, kind, date, place, people, a one-line summary, how it is told ("it is said" etc.), themes, violence level, a short verbatim quote, and flags for "continues from the previous page / on to the next". Pages with no story return nothing. **6,564 pages are worth reading** (293 are too short, such as covers and blanks). Sources: the 24 in-scope books. Out of scope: Anglo-Sikh Wars, post-1839 volumes, Heath's army book, Shaheeds Part II.

**Stage 2. Group (the counting step).**
1. Code clusters unit records that look like the same story (shared people, place, year, title words), using the glossary names so "Kapur Singh", "Kapoor Singh" and "Nawab Kapur Singh" collide.
2. A model reads *only the one-line summaries* of each cluster (not full pages, so it is cheap) and confirms "same story / different story / part of a larger story".
3. Code stitches units across pages using the continues flags, so a story told over pages 29–31 is one story.
4. Code **counts** per story: pages, distinct books, independent traditions (Gian Singh and Bhangu count as one tradition), earliest and latest source, and the longest telling, which becomes the "full telling" location.

**Stage 3. Write the cards.** For each story the model gets *only the pages in its cluster* (not the whole book), and writes the TL;DR, context, paragraph and the agreement/disagreement notes from those pages alone. A more capable model (Sonnet) does this. Pilot first on 20 stories.

**Stage 4. Check.** Automatic: every quote must be an exact substring of the cited page; every person must match the glossary or be flagged as new; every page number must exist; every story needs at least one location. Human: you or a reviewer read a random 20 cards against their pages; cards are marked `unchecked` until someone has done so.

## What "counting" means here
- **Pages**: how many pages tell the story. **Books**: how many different books. **Independent traditions**: Gian Singh and Bhangu are one tradition; Gupta, Narang, Khushwant Singh and Ganda Singh are the documented layer; Cunningham and Prinsep are outside accounts.
- A story told by 12 books is a safe spine. A story told by one book is either a hidden gem or a one-source claim. The card shows which.
- These counts replace the keyword ratings in the catalog, which were only a ceiling.

## Cost (measured, then projected)
The pilot ran 3 pages on both models.

| | Measured per page (no batch) | Projection, 6,564 pages, batch |
|---|---|---|
| Sonnet 5.5, full card schema | $0.019–0.039 | about **$80** |
| Sonnet 5.5, slim schema (stage 1 only) | about $0.012 | about **$33** |
| Haiku 5.5, slim schema | about $0.002 | about **$2** |

**Correction:** I earlier told you $5–7. That was for reading only, not for structured output. Output tokens cost 5× more than input, so detailed records are the expensive part. The plan above keeps the detailed card-writing for Stage 3 and uses the slim schema for the full read.

**Haiku risk:** in the pilot Haiku missed a story on the Gian Singh page (1 of 2) and ran out of room on a dense page, which gave bad JSON. So Stage 1 needs a model test before we commit: run 10 varied pages on both models with the slim schema and compare how many stories each finds. If Haiku finds at least about 85% of what Sonnet finds, use Haiku for the full read (about $2) and Sonnet for cards (about $5–10 for 300 stories). If not, use Sonnet for the full read (about $33).

**Total expected: about $10–45**, depending on that test. A hard spending cap is set in the script, and the run can be resumed.

## Safeguards so it counts
- Pilot of 10 pages on both models before anything large; I show you the output.
- Spending cap and a running cost log; the batch can be stopped.
- Every page gets a record (even empty), so we can prove coverage: 6,564 pages in, 6,564 records out, any failures re-run.
- Prompt rules: use only the page; no outside knowledge; say when text is garbled; record the hedge words so legends are not presented as facts.
- Gian Singh pages are machine translations of OCR, so every card built from them carries the "translation, not reviewed by a Punjabi reader" flag.
- Records are saved as files in `research/data/extract/` and the cards in `research/findings/cards/`; the cards are tracked in git, the raw page records are not.

## Decisions for you
1. OK to run the 10-page Haiku-vs-Sonnet test (about $0.30)?
2. Scope: keep the current scope (1708 to the 1820s), or widen it?
3. Card format: Markdown files (one per story) plus one CSV index for filtering, as drafted above?
