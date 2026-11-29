# 🎨 Art Direction

A **separate store from history**. Its job is to answer: *what did people, clothes, weapons, buildings and landscapes of this era look like?*

## 1. Sources
| Source | Role | Notes |
|---|---|---|
| [Emily Eden (Indigo Art)](https://www.indigoart.in/artist/profile/emily-eden) | Court and portrait reference, faces, dress, 1830s | Historical, check licence per image |
| [18th-Century Sikh Misals (Google Arts & Culture / Sikh Foundation)](https://artsandculture.google.com/story/18th-century-sikh-misals-sikh-foundation/EQWR-3x_bB88IQ?hl=en) | Misl-era visuals | Check licence, link back instead of copying where unclear |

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
