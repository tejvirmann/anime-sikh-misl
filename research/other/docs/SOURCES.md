# Data sources and how to cite them

Every claim in `story/` should carry a citation in the form **`ABBR p.N`** (books: PDF page), **`ABBR hh:mm:ss`** (videos) or **`ABBR /slug`** (web). The abbreviation is looked up in the table below. The same abbreviations are used in [research/findings/CATALOG.md](../../findings/CATALOG.md).

**Page numbers are PDF page numbers**, not the number printed on the page. Open the PDF at that page to check. For Gian Singh (SK1, SK2, RK1, RK2) the page is the page of the English machine translation, which maps one-to-one to the same page of the Punjabi PDF.

To get a citation for anything you find: `python index/search.py "query"` prints `source  loc`, and `cite.get_page(src, loc)` returns the whole page (see [SEARCH.md](SEARCH.md)).

## Trust levels
| Tier | Meaning | Use it for |
|---|---|---|
| **Documented** | Modern scholarly history, or a contemporary record, with footnotes | Dates, names, what happened |
| **Traditional** | Sikh chronicle written 80–150 years after the events (Bhangu 1841, Gian Singh 1880s–90s) | Rich stories and colour; verify the details |
| **Hostile/outside** | Persian chronicles, British officers | A second view, often the "ugly" side |
| **Tertiary** | Video lectures, web summaries | Leads only. Never the final citation |

Note on independence: Bhangu and Gian Singh are one tradition (Gian Singh draws on Bhangu). Two hits from them are not two independent confirmations.

## Books (27)
| Abbr | Book | Author | Years / scope | Tier |
|---|---|---|---|---|
| **SK1** | Shamsher Khalsa Part 1 (English machine translation of the Punjabi) | Giani Gian Singh, 1892 | Banda Singh Bahadur 1708–16 | Traditional |
| **SK2** | Shamsher Khalsa Part 2 (translation) | Giani Gian Singh | After Banda to Zaman Shah, 1716–1798 | Traditional |
| **RK1** | Raj Khalsa Part 1 (translation) | Giani Gian Singh | Ranjit Singh and his successors, 1780–1849 | Traditional |
| **RK2** | Raj Khalsa Part 2 (translation) | Giani Gian Singh | Phulkian states (Patiala, Nabha, Jind) and Faridkot, Kapurthala | Traditional |
| **Bhangu** | Sri Gur Panth Prakash, vol. 2 (trans. Kulwant Singh) | Rattan Singh Bhangu, 1841 | Banda to the misls | Traditional |
| **GS-Banda** | Life of Banda Singh Bahadur | Ganda Singh | Banda, from contemporary records | Documented |
| **TS-GS** | A Short History of the Sikhs, vol. 1 | Teja Singh and Ganda Singh | 1469–1765 | Documented |
| **JassaAhl** | Sardar Jassa Singh Ahluwalia | Ganda Singh | Life of the supreme commander | Documented |
| **KS1** | A History of the Sikhs, vol. 1 (1469–1839) | Khushwant Singh | Whole period | Documented |
| **KS2** | A History of the Sikhs, vol. 2 (1839–2004) | Khushwant Singh | After Ranjit Singh | Documented |
| **HRG2** | History of the Sikhs vol. 2: Evolution of Sikh Confederacies 1707–69 | Hari Ram Gupta | Banda to the misls rise | Documented |
| **HRG3** | History of the Sikhs vol. 3: Sikh Domination of the Mughal Empire 1764–1803 | Hari Ram Gupta | Misls rule | Documented |
| **HRG4** | History of the Sikhs vol. 4: The Sikh Commonwealth (Rise and Fall of the Misls) | Hari Ram Gupta | The twelve misls | Documented |
| **HRG5** | History of the Sikhs vol. 5: The Sikh Lion of Lahore 1799–1839 | Hari Ram Gupta | Ranjit Singh | Documented |
| **Narang** | History of Punjab 1500–1858 | Kirpal Singh Narang | Whole period | Documented |
| **Grewal** | The Sikhs of the Punjab | J. S. Grewal | Whole period | Documented |
| **Persian** | Sikh History from Persian Sources | Grewal and Habib (eds) | Mughal-side accounts | Hostile/outside |
| **Cunn** | History of the Sikhs | J. D. Cunningham, 1849 | British officer's history | Outside |
| **Prinsep** | Origin of the Sikh Power in the Punjab, and Political Life of Maha-raja Runjeet Singh | H. T. Prinsep, 1834 | Contemporary British view | Outside |
| **Seetal** | The Sikh Empire and Maharaja Ranjeet Singh | Sohan Singh Seetal | Ranjit Singh | Documented |
| **BriefMisl** | Brief History of the Sikh Misls | Sikh Missionary College | Short overview | Tertiary |
| **Shaheeds1** | The Sikh Martyrs (Shaheeds), Part I (to 1762) | Sawan Singh | Martyrs, with devotional framing | Traditional |
| **Shaheeds2** | The Sikh Martyrs, Part II (1763–1947) | Sawan Singh | Martyrs | Traditional |
| **Generals** | The Khalsa Generals | Gurbaksh Singh | Sikh commanders | Tertiary |
| **HSN-Nayyar** | Life and Accomplishments of Sardar Hari Singh Nalwa | Gurbachan Singh Nayyar | Hari Singh Nalwa | Documented |
| **HSN-Sandhu** | General Hari Singh Nalwa | Autar Singh Sandhu | Hari Singh Nalwa | Documented |
| **Heath** | The Sikh Army 1799–1849 | Ian Heath | Army, weapons, uniforms (useful for art) | Documented |

## Videos (4) and web (2)
| Abbr | What | Cite as |
|---|---|---|
| **Vid1–Vid4** | Four-part lecture series on the Sikh misls (transcripts in the database as `part1-…` to `part4-…`) | `Vid3 00:04:26` |
| **MS** | missionsikhism.org event pages (9 pages) | `MS /vadda-ghallughara` |
| **Daarji** | Blog post "The Sikh Confederacy: Thundering Horsemen of the Lakhi Forest" (iamdaarji.blogspot.com, 2011). Author says "I am not a historian". Useful for the 12-misl table, Sarbat Khalsa twice a year, tactics, a Forster quote. **Contains errors** (e.g. calls Jassa Singh Ahluwalia a Ramgarhia; says Phulkian was expelled from the Dal Khalsa). Tertiary: leads only | `Daarji /sikh-confederacy-lakhi-forest` |

Videos and the web site are for finding leads only. Cite a book instead where possible.

## Not yet in the database
Five books are waiting (see [research/other/history/status.md](../history/status.md)), and the Anglo-Sikh Wars Punjabi book is not yet OCRed. The full triage of the 361 PDFs we looked at, with the keep/skip decision for each, is in [research/other/history/sources.md](../history/sources.md).

## Where the source files live (git-ignored, local only)
- `research/data/raw/` the original PDFs
- `research/data/text-clean/<book>/` cleaned page text
- `research/data/translation/` the Gian Singh English translations
- `research/data/index/books/<book>/TOC.md` per-book table of contents
- `research/data/index/MASTER-INDEX.md` every source with its page counts
- `research/data/index/search.db` the full-text index
