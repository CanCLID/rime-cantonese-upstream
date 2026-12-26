[粵語](README.md)

<p align="center">
  <a href="https://canclid.org/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/canclid-lockup-horizontal-on-dark.svg"/>
      <source media="(prefers-color-scheme: light)" srcset="./assets/canclid-lockup-horizontal.svg"/>
      <img src="./assets/canclid-lockup-horizontal.svg" alt="CanCLID — Cantonese Computational Linguistics Infrastructure Development Workgroup" width="240"/>
    </picture>
  </a>
</p>

<h1 align="center">rime-cantonese Upstream Word List</h1>

<p align="center">
  <a href="https://creativecommons.org/licenses/by/4.0/"><img src="https://img.shields.io/badge/License-CC_BY_4.0-0969da?style=flat&labelColor=12151C" alt="License: CC BY 4.0" height="24"/></a>
  <a href="https://github.com/CanCLID/rime-cantonese-upstream/actions/workflows/validate-and-sort.yml"><img src="https://img.shields.io/github/actions/workflow/status/CanCLID/rime-cantonese-upstream/validate-and-sort.yml?style=flat&label=Validation&labelColor=12151C&logo=github&logoColor=white" alt="Validation" height="24"/></a>
  <picture><source media="(prefers-color-scheme: dark)" srcset="./assets/badges/divider-dark.svg"/><source media="(prefers-color-scheme: light)" srcset="./assets/badges/divider-light.svg"/><img src="./assets/badges/divider-light.svg" alt="" height="24"/></picture>
  <a href="https://github.com/rime/rime-cantonese"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/badges/rime-cantonese-dark.svg"/><source media="(prefers-color-scheme: light)" srcset="./assets/badges/rime-cantonese-light.svg"/><img src="./assets/badges/rime-cantonese-light.svg" alt="rime-cantonese" height="24"/></picture></a>
  <a href="https://t.me/rime_cantonese"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/badges/telegram-en-dark.svg"/><source media="(prefers-color-scheme: light)" srcset="./assets/badges/telegram-en-light.svg"/><img src="./assets/badges/telegram-en-light.svg" alt="Telegram Group" height="24"/></picture></a>
</p>

<p align="center">
  Developed and maintained by the <a href="https://canclid.org/">Cantonese Computational Linguistics Infrastructure Development Workgroup (CanCLID)</a>.<br/>
  Released under the <a href="https://creativecommons.org/licenses/by/4.0/">Creative Commons Attribution 4.0 International License (CC BY 4.0)</a>.
</p>

This repo serves as the upstream data storage for [rime-cantonese](https://github.com/rime/rime-cantonese). The rime-cantonese repo regularly pulls data from this repo and compiles the lexicon.

## Structure

This repo contains seven core CSV files:

1. `char.csv`: Single characters and their readings (`char,jyutping,pron_rank,tone_var,literary_vernacular,comment`)
1. `variant.csv`: Character variant rankings (`char,class,normal_char,comment`)
1. `word.csv`: General lexical words, four-character idioms, and Hanzi ideophones (`char,jyutping`)
1. `phrase.csv`: Complete multi-word phrases, A-not-A / verb-complement constructions, proverbs, and sayings (`char,jyutping`)
1. `fragment.csv`: High-frequency IME decoding fragments for 1-gram disambiguation only, kept separate from lexical entries (`char,jyutping`)
1. `proper_nouns.csv`: Proper nouns including place names, directions, transit stations, streets, people, and organizations (`char,jyutping,category`)
1. `lettered.csv`: Cantonese alphanumeric and Latin-script mixed vocabulary (`char,jyutping`)

### Classification Standard (`word.csv` vs. `phrase.csv` vs. `fragment.csv`)

To balance real-world IME fluency with clean lexical data for dictionary, TTS, and NLP downstream consumers, pure-Han multi-character entries follow four gates (deduplication priority: `proper_nouns.csv` → `word.csv` → `phrase.csv` → `lettered.csv` → `fragment.csv`):

- **Gate 0 (Pre-admission)**: Fix single-character or base-word frequency imbalances in `essay-cantonese.txt` first; skip combinations that already decode Top-1 without user history; reject simplified or non-standard white characters.
- **`word.csv`**: Standalone dictionary headwords, compounds, idioms, and ideophones (e.g., `句末助詞`, `廣播腔`, `最新版`, `常用字`, `粵語區`).
- **`phrase.csv`**: Syntactically and semantically complete expressions, A-not-A questions, verb-complement/object collocations, and proverbs that can stand alone (e.g., `喺唔喺度`, `知唔知`, `啱唔啱`, `聽得明`, `分唔清`, `搭巴士`, `仲喺度`, `最緊要`).
- **`fragment.csv`**: Non-lexical adjacent sequences retained solely to prevent 1-gram homophone hijacking or mis-segmentation in real typing — including left-dangling particles/classifiers (`嘅事`, `咗你`, `個名`), right-dangling incomplete chunks (`我都`, `我想`, `佢就`, `就冇`, `都未`, `我都想`), and high-frequency cross-boundary collocations (`話我`, `變咗`, `見過`, `講過`, `先係`, `我先`). Borderline cases default to `fragment.csv`, and non-IME downstream consumers may omit it safely.

## Data sources

Source of single character entries

- LSHK 電腦用漢字粵語拼音表 https://github.com/lshk-org/jyutping-table

Consultant resources for single character entries

- [Unihan 12.0 kCantonese](https://www.unicode.org/charts/unihan.html)
- [粵語審音配詞字庫](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-can/)
- [《廣州話正音字典》](https://github.com/jyutnet/cantonese-books-data/tree/master/2004_%E5%BB%A3%E5%B7%9E%E8%A9%B1%E6%AD%A3%E9%9F%B3%E5%AD%97%E5%85%B8)

Source of word entries

- [Jyutjyu (粵語辭叢)](https://github.com/jyutjyucom/jyutjyu)
- [CRAT Wordlist (粵音朗讀測試字詞表)](https://github.com/cala-hk/crat-wordlist)
- [粵典](https://words.hk/faiman/analysis/wordslist/)
- [冚唪唥粵文](https://hambaanglaang.hk/)
- [Wiktionary](https://en.wiktionary.org/), [Wikidata](https://www.wikidata.org/), and [Cantonese Wikipedia](https://zh-yue.wikipedia.org/) proper-noun transcriptions
- [DATA.GOV.HK](https://data.gov.hk/) Hong Kong SAR Government Open Data (official road network, streets, and country trails)
- [《實用廣州話分類詞典》](https://github.com/rime/rime-cantonese/blob/build/lexicons/%E3%80%8A%E5%AF%A6%E7%94%A8%E5%BB%A3%E5%B7%9E%E8%A9%B1%E5%88%86%E9%A1%9E%E8%A9%9E%E5%85%B8%E3%80%8B.tsv)
- A Dictionary of Cantonese Slang
- 《廣州話詞典》
- 《地道廣州話用語》

## Credits

- laubonghaudoi
- Ayaka
- Leimaau
- Chaak
- Bing Cheung
- Cherry
- Lili Ou
- Philip Wong
- Henry Chan
- Alex Man
