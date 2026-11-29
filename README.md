<div align="center">

# ⚔️ Anime Sikh Misl

**A kids-friendly, high-quality anime about the Sikh Misl period (1708–1849)** <br>
*Scattered warriors → a confederacy → a kingdom → a story the diaspora can see itself in.*

`status: research & planning` · `format: anime series` · `audience: kids + families`

</div>

---

## 🎯 Vision

A character-driven anime in the spirit of *Avatar: The Last Airbender* and *Kingdom*, where heroes grow, fail, and learn. Every episode carries one clear, "nutritious" lesson (in the tradition of sakhis like Guru Nanak Dev Ji and the roti of Malik Bhago and Bhai Lalo).

**Core theme (shown, never preached):** people who were separated found strength by coming together.

**Goals**
- Reconnect Sikh and Punjabi youth with their history and culture
- Earn the trust of Punjabi scholars and institutions (SGPC, universities)
- Premiere episodes at gurdwaras and community spaces across the US
- Cast well-known Sikh voices

## 🗺️ Story arcs (draft)

| Arc | Years | Hook |
|---|---|---|
| Survival | 1716–1748 | A persecuted people lives in forests and ravines |
| Coming together | 1748–1765 | Dal Khalsa forms; Misls rise |
| The Confederacy | 1765–1799 | Twelve chiefs, rivalries, a shared purpose |
| The Rise | 1780–1801 | A boy grows into Maharaja Ranjit Singh |
| The Empire | 1801–1839 | Unification, expansion, diplomacy |
| The Fall | 1839–1849 | Succession crisis, politics, Anglo-Sikh Wars |

> Historical fiction: real events are the spine; inner lives and composite characters fill the gaps. Sacred figures are portrayed with care. Details live in the private notes.

## 📚 Sources

### Primary reference books (the two big ones)
| Source | Use |
|---|---|
| [Sikh Missionary Society publications](https://www.sikhmissionarysociety.org/sms/smspublications/) | Large catalogue of Sikh history texts, to be triaged |
| [Hari Ram Gupta, *History of the Sikhs Vol. 4: The Sikh Commonwealth, or Rise and Fall of the Misls*](https://library.gurmat.info/download/history-of-the-sikhs-the-sikh-commonwealth-or-rise-and-fall-of-sikh-misls-volume-4-hari-ram-gupta.pdf) | Core text on the Misls |

### Video series: Madaan Maps ([channel](https://www.youtube.com/@madaanmapstv))
| # | Episode | Period |
|---|---|---|
| 1 | [Dark Period of Sikh History](https://www.youtube.com/watch?v=eBoVfQtrRuw) | 1716–1753 |
| 2 | [Invasions of Ahmed Shah Abdali, Marathas in Punjab](https://www.youtube.com/watch?v=NNATvwefGYo) | 1748–1772 |
| 3 | [The Sikh Misls, Sikh Confederacy](https://www.youtube.com/watch?v=YzyKCDuGqhI) | 1765–1799 |
| 4 | [Rise of Sikh Empire, Maharaja Ranjit Singh](https://www.youtube.com/watch?v=WC98RZDtxNk&list=PLf8tk9k0zohafwLcR2-b1TeIbpp_Gz1AX) | 1799–1839 |

### Art direction
| Source | Use |
|---|---|
| [Emily Eden (Indigo Art)](https://www.indigoart.in/artist/profile/emily-eden) | Period portraits of the Sikh court, for costume, faces and setting |
| [18th-Century Sikh Misals (Google Arts & Culture / Sikh Foundation)](https://artsandculture.google.com/story/18th-century-sikh-misals-sikh-foundation/EQWR-3x_bB88IQ?hl=en) | Visual reference for the Misl era |

## 🧠 Knowledge system (planned)

```
sources ──► extract (PDF/OCR, transcripts) ──► page/timestamp-tagged text
        ──► index (SQLite FTS5 + embeddings) ──► verified timeline ledger
        ──► MCP server: search · get_passage · timeline · cite
```

- **History store:** every passage keeps book → chapter → section → page, so every answer is citable.
- **Verified ledger:** a hand-checked table of events, people and dates, each linked to its sources.
- **Art store:** a separate image library with metadata (artist, date, subject, source, licence).
- **Video store:** transcripts with timestamps and deep links.

## 🗂️ Repo layout

```
README.md     ← the only tracked file
notes/        ← private research notes (git-ignored)
art/          ← reference art (git-ignored)
videos/       ← local videos (git-ignored)
data/         ← extracted text, indexes (git-ignored)
```

> This repository is private. Everything except this README is git-ignored on purpose.
