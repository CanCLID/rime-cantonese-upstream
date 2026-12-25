[English](README-en.md)

<p align="center">
  <a href="https://canclid.org/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/canclid-lockup-horizontal-on-dark.svg"/>
      <source media="(prefers-color-scheme: light)" srcset="./assets/canclid-lockup-horizontal.svg"/>
      <img src="./assets/canclid-lockup-horizontal.svg" alt="CanCLID 粵語計算語言學基礎建設組" width="240"/>
    </picture>
  </a>
</p>

<h1 align="center">rime-cantonese 上游詞表</h1>

<p align="center">
  <a href="https://creativecommons.org/licenses/by/4.0/"><img src="https://img.shields.io/badge/%E6%8E%88%E6%AC%8A-CC_BY_4.0-0969da?style=flat&labelColor=12151C" alt="License: CC BY 4.0" height="24"/></a>
  <a href="https://github.com/CanCLID/rime-cantonese-upstream/actions/workflows/validate-and-sort.yml"><img src="https://img.shields.io/github/actions/workflow/status/CanCLID/rime-cantonese-upstream/validate-and-sort.yml?style=flat&label=%E8%B3%87%E6%96%99%E6%A0%A1%E9%A9%97&labelColor=12151C&logo=github&logoColor=white" alt="資料校驗" height="24"/></a>
  <picture><source media="(prefers-color-scheme: dark)" srcset="./assets/badges/divider-dark.svg"/><source media="(prefers-color-scheme: light)" srcset="./assets/badges/divider-light.svg"/><img src="./assets/badges/divider-light.svg" alt="" height="24"/></picture>
  <a href="https://github.com/rime/rime-cantonese"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/badges/rime-cantonese-dark.svg"/><source media="(prefers-color-scheme: light)" srcset="./assets/badges/rime-cantonese-light.svg"/><img src="./assets/badges/rime-cantonese-light.svg" alt="rime-cantonese" height="24"/></picture></a>
  <a href="https://t.me/rime_cantonese"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/badges/telegram-zh-dark.svg"/><source media="(prefers-color-scheme: light)" srcset="./assets/badges/telegram-zh-light.svg"/><img src="./assets/badges/telegram-zh-light.svg" alt="Telegram 交流組" height="24"/></picture></a>
  <a href="https://github.com/CanCLID/rime-cantonese-upstream/issues"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/badges/contribute-zh-dark.svg"/><source media="(prefers-color-scheme: light)" srcset="./assets/badges/contribute-zh-light.svg"/><img src="./assets/badges/contribute-zh-light.svg" alt="參與貢獻" height="24"/></picture></a>
</p>

<p align="center">
  本項目由<a href="https://canclid.org/">粵語計算語言學基礎建設組 CanCLID</a>開發同維護，全庫循「<a href="https://creativecommons.org/licenses/by/4.0/">共享創意-署名 4.0 國際（CC BY 4.0）</a>」協議發佈。
</p>

本倉庫係 [rime-cantonese](https://github.com/rime/rime-cantonese) 嘅上游詞表。rime-cantonese 作為下游輸入法碼表會通過 CI 自動從本倉庫揸取更新構建新碼表。

## 結構

呢個上游詞表將所有條目分成以下六個核心文件：

1. `char.csv`：單字音（`char,jyutping,pron_rank,tone_var,literary_vernacular,comment`）
1. `variant.csv`：異體字分類降權表（`char,class,normal_char,comment`）
1. `word.csv`：通用詞彙（包括普通詞、四字成語及純漢字擬聲詞；`char,jyutping`）
1. `phrase.csv`：跨詞短語、口語構式碎片、俗語、諺語、歇後語（`char,jyutping`）
1. `proper_nouns.csv`：專有名詞（嶺南及各地地名、方位、車站、路名、交通、人名、機構品牌等；`char,jyutping,category`）
1. `lettered.csv`：含拉丁字母、數字或符號嘅粵語混雜詞彙與外來語（`char,jyutping`）

### 單字收錄 `char.csv` 格式説明

| char         | jyutping                 | pron_rank                                                                                                                 | tone_var                                               | literary_vernacular                                                      | comment                                                                                                                                               |
| ------------ | ------------------------ | ------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------ | ------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| 漢字 Unicode | 粵拼：漢字對應嘅粵拼發音 | 發音常見度： <ul><li>`預設`：必須且唯一，常用度一定最高</li><li>`常用`：可以有多於一個</li><li>`罕見`</li><li>`棄用`</li> | 該發音是否本調變調：<ul><li>`本調`</li><li>`變調`</li> | 該發音是否文白異讀：<ul><li>`無`</li><li>`文讀`</li><li>`白讀`</li></ul> | 該發音例子、解釋：<ul><li>如果係罕見音，唔可以留空</li><li>如果個發音無能產性，就放例詞</li><li>可以放發音來源</li><li> 唔可以有半角逗號`,`</li></ul> |

高升變調唔歸入`白讀`，歸入`變調`。`-aak`/`-ak`互換、`ek`/`ik`等等先歸入`白讀`。濁上歸去嘅陽去讀音歸入`文讀`，陽上讀音歸入`白讀`。

### 單字收錄 `variant.csv` 格式説明

`variant.csv` 係用嚟將一啲異體字壓低個排序。因為 `essay` 收集數據嘅範圍書面語比較多，一啲粵語先用嘅字頻率反而會低過啲其他語言嘅異體字，所以要根據呢個表去調校返單字嘅排序。

| char | class                                                                                                                                       | normal_char       | comment |
|------|---------------------------------------------------------------------------------------------------------------------------------------------|-------------------|---------|
| 漢字   | 分類： <ul><li>`罕見`：古代使用嘅異體，而家唔流行</li><li>`古文`：古文隸定字</li><li>`日文`：日文使用嘅「新字體」或者「國字」</li><li>`韓文`：韓國漢字，例如「乭」、「兺」</li><li>`來歷不明`：GS源嘅漢字</li></ul> | 現代繁體中文使用嘅常用字（如適用） | 其他解釋    |

正常嚟講字表唔應該有簡化字（例如：银、纲），但係部分簡體中文會用到嘅字屬於俗字或者古字，例如「国」、「网」、「碍」，呢啲 case 就可以標做「罕見」。

標成「日文」唔代表得日文先用，大部分日文新字體都係以前曾經流通過嘅字形。

## 收錄原則

### 單字

- 區分 ng-/∅- 聲母，統一剩收原讀音，唔收混淆後嘅讀音。
- 除簡化漢字外，所有異體字字形都收錄。字形轉換交畀 [OpenCC](https://github.com/BYVoid/OpenCC) 處理。
- 唔收懶音，例如 n-/l- 混淆音

### 詞語

- 同單字音一樣，區分 ng-/∅- 聲母。
- 所有詞條全部標準化成 OpenCC 字形。
- 詞語標音全部記作實際發音，即係變調後嘅發音。

## 數據源

單字音主數據源

- LSHK 電腦用漢字粵語拼音表 https://github.com/lshk-org/jyutping-table

參考數據源

- [Unihan 12.0 kCantonese](https://www.unicode.org/charts/unihan.html)
- [粵語審音配詞字庫](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-can/)
- [《廣州話正音字典》](https://github.com/jyutnet/cantonese-books-data/tree/master/2004_%E5%BB%A3%E5%B7%9E%E8%A9%B1%E6%AD%A3%E9%9F%B3%E5%AD%97%E5%85%B8)

詞條主數據源

- [粵語辭叢 (Jyutjyu)](https://github.com/jyutjyucom/jyutjyu)
- [粵音朗讀測試字詞表 (CRAT Wordlist)](https://github.com/cala-hk/crat-wordlist)
- [粵典](https://words.hk/faiman/analysis/wordslist/)
- [冚唪唥粵文](https://hambaanglaang.hk/)
- [維基詞典 (Wiktionary)](https://en.wiktionary.org/)、[維基數據 (Wikidata)](https://www.wikidata.org/) 及[粵文維基百科](https://zh-yue.wikipedia.org/)專名標音
- [資料一線通 (data.gov.hk)](https://data.gov.hk/) 香港特別行政區政府開放數據（官方道路網絡、街道及郊遊徑名冊）
- [《實用廣州話分類詞典》](https://github.com/rime/rime-cantonese/blob/build/lexicons/%E3%80%8A%E5%AF%A6%E7%94%A8%E5%BB%A3%E5%B7%9E%E8%A9%B1%E5%88%86%E9%A1%9E%E8%A9%9E%E5%85%B8%E3%80%8B.tsv)
- A Dictionary of Cantonese Slang
- 《廣州話詞典》
- 《地道廣州話用語》

## 貢獻人員名單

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
