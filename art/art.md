# 🎨 Art Direction

A **separate store from history**. Its job is to answer: *what did people, clothes, weapons, buildings and landscapes of this era look like?*

## 1. Sources
| Source | Role | Notes |
|---|---|---|
| [Emily Eden (Indigo Art)](https://www.indigoart.in/artist/profile/emily-eden) | Court and portrait reference, faces, dress, 1830s | Historical, check licence per image |
| [18th-Century Sikh Misals (Google Arts & Culture / Sikh Foundation)](https://artsandculture.google.com/story/18th-century-sikh-misals-sikh-foundation/EQWR-3x_bB88IQ?hl=en) | Misl-era visuals | Check licence, link back instead of copying where unclear |

### Findings from research
| Item | Note |
|---|---|
| [Eden, *Portraits of the Princes and People of India* (1844), Royal Collection Trust](https://rct.uk/collection/1070252/portraits-of-the-princes-and-people-of-india-by-miss-eden-drawn-on-stone-by-l) | Full 1844 lithograph series. Includes Ranjit Singh and his horse and jewels |
| [Princeton Picturesque catalogue](https://dpul.princeton.edu/picturesque/catalog/gm80j182c) | Hand-coloured Ranjit Singh plate marked "No Known Copyright" |
| [Asian Art Museum: The Late Maharaja Runjeet Singh](https://searchcollection.asianart.org/objects/13537/the-late-maharaja-runjeet-singh) | Another print of the series |
| [Sikh Art from the Kapany Collection (free PDF)](https://www.sikhfoundation.org/wp-content/uploads/Sikh_Art_from_the_Kapany_Collection_full.pdf) | 2017 book released online by the Sikh Foundation, 15 scholar essays |
| [Paintings from the Sikh Courts, Royal Collection](https://www.rct.uk/collection/exhibitions/eastern-encounters/the-queens-gallery-buckingham-palace/the-georgians-and-india/paintings-from-the-sikh-courts) | Court painting reference |
| [The Wallace Collection: The Sikh Empire](https://www.wallacecollection.org/explore/explore-in-depth/the-sikh-empire/) | Arms and armour |
| [Montreal Museum of Fine Arts Sikh art](https://www.mbam.qc.ca/en/articles/the-mmfa-acquires-a-unique-collection-of-sikh-art/) | Kapany gift, dedicated Sikh art space |

⚠️ **Important:** the Google Arts & Culture "18th-Century Sikh Misals" paintings of Misl leaders are **modern commissions by Devender Singh**, not period originals. Good for subject and costume ideas, but not proof of how people looked in the 1700s. Eden's drawings (1830s) are real eyewitness portraits, but only of the Empire era, not the early Misl years. For 1700s looks, rely on period Pahari and Mughal-style paintings and written descriptions in the books.

To add: Sikh court paintings, Pahari and Lahore school, museum collections, period maps, arms and armour.

## 2. Storage (git-ignored)
```
art/
  art.md
  images/<id>.jpg
  meta/<id>.json
  index.csv
```

### Metadata per image
`id · title · artist · date · period · subject (person / place / weapon / dress / architecture) · people · colours · materials · source_url · licence · notes · tags`

## 3. Retrieval
- Tag search over `index.csv`.
- Optional image embeddings (CLIP) for "find things that look like this".
- Reference boards per character/location, kept in `boards/`.

## 4. Style notes (to fill in)
- Character design sheets: dress, turbans, weapons by Misl
- Colour palettes by location
- What we keep faithful vs. stylise for anime
