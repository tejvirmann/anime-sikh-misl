# The anime: what we need, and where it lives

This folder is the show. The history is in [../research/](../research/README.md). Every file here should trace back to a story card or be tagged invented (✱).

Tags: ✅ documented · ◻ one source · ⚠ books disagree · ✱ invented.

## What an AI-era anime needs (the inputs)

In the AI era the work moves from drawing frames to **writing exact inputs** that generators and humans can follow. Each input is a document that stays true from the first episode to the last.

| # | Input | Why a generator needs it | Folder | Status |
|---|---|---|---|---|
| 1 | **Premise and tone** (pitch, logline, rules: no magic, kid-safe, accuracy first) | Keeps every episode on one idea | [bible/](bible/) | draft: [pitch.md](bible/pitch.md), [series-bible.md](bible/series-bible.md) |
| 2 | **Season and episode outline** (arcs, cliffhangers, who knows what) | Order and stakes | [bible/](bible/) | seasons 1–3 outlined |
| 3 | **Storylines** (each: want, fear, journey, lesson, payoff) | The Naruto-style layers: many threads at once | [storylines/](storylines/) | draft [storylines.md](storylines/storylines.md) |
| 4 | **Character sheets**: look, age by year, clothes, voice, flaw, want, fear, habit | The same face every shot; the same voice every line | [characters/](characters/) | list exists, **no design sheets yet** |
| 5 | **Relationships and mentors** | Who can say what to whom | [characters/](characters/), [storylines/connections.md](storylines/connections.md) | draft |
| 6 | **World rules**: timeline, places, language, light episodes (slice of life) | Settings and background extras | [world/](world/) | timeline, slice-of-life drafted |
| 7 | **Scripts** (dialogue, action, beats per scene) | The actual episode | [scripts/](scripts/) | episode 1 draft only |
| 8 | **Shot list / storyboard**: framing, camera, duration per shot | What each generated clip is | `scripts/` (to create) | none |
| 9 | **Style guide + moodboard**: palette, line, background, costume, weapons, buildings | Look consistency across shots | [art/](art/) | moodboard + accuracy notes; **no style frame yet** |
| 10 | **Reference library**: period images per era and region | Accuracy | [art/](art/) | partial, mostly 1780s and later |
| 11 | **Voice and music brief**: languages, accents, instruments, songs | Dubbing and score | [art/accuracy/](art/accuracy/README.md) | notes only |
| 12 | **Production tracker**: episode, shot, tool, prompt, seed, cost, approved? | Money and rework | `anime/production/` (to create) | none |
| 13 | **Review gates**: scholar check, community check, kid-safety check | Trust | `anime/production/` | not started |

## Layout

```
anime/
  bible/        premise, series bible, seasons, pitch
  storylines/   the threads, mentorship ties
  characters/   cast, outsiders, relationships, lineage
  world/        timeline, slice-of-life, your 18th-century guide
  scripts/      episode scripts (and later shot lists)
  art/          moodboard (.mb + content/), art rules, accuracy (dialogue, dress, music)
```

## Biggest gaps before an episode can be made

1. Decide the **present window** for Season 1 (1729–64 vs 1762–86). See [storylines.md](storylines/storylines.md) Part 4.
2. **Character sheets with faces and clothes** for the first 8 people.
3. A **style frame**: one finished picture that defines the look.
4. Episode 1: script → shot list → storyboard.
5. A **Punjabi-reading reviewer** and a scholar for each early episode.
