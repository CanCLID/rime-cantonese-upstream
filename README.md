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
</p>

<p align="center">
  本項目由<a href="https://canclid.org/">粵語計算語言學基礎建設組 CanCLID</a>開發同維護，全庫循「<a href="https://creativecommons.org/licenses/by/4.0/">共享創意-署名 4.0 國際（CC BY 4.0）</a>」協議發佈。
</p>

本倉庫係 [rime-cantonese](https://github.com/rime/rime-cantonese) 嘅上游詞表。rime-cantonese 作為下游輸入法碼表會通過 CI 自動從本倉庫揸取更新構建新碼表。

## 結構

呢個上游詞表將所有條目分成以下七個核心文件：

1. `char.csv`：單字音（`char,jyutping,pron_rank,tone_var,literary_vernacular,comment`）
1. `variant.csv`：異體字分類降權表（`char,class,normal_char,comment`）
1. `word.csv`：通用詞彙（包括普通詞、四字成語及純漢字擬聲詞；`char,jyutping`）
1. `phrase.csv`：完整跨詞短語、口語正反問／動補構式、俗語、諺語、歇後語（`char,jyutping`）
1. `fragment.csv`：輸入法高頻解碼碎片（純為補救 1-gram 切分與同音劫持而設，非獨立語言學詞條；`char,jyutping`）
1. `proper_nouns.csv`：專有名詞（嶺南及各地地名、方位、車站、路名、交通、人名、機構品牌等；`char,jyutping,category`）
1. `lettered.csv`：含拉丁字母、數字或符號嘅粵語混雜詞彙與外來語（`char,jyutping`）

### `word.csv`、`phrase.csv` 同 `fragment.csv` 分流標準

為咗同時兼顧輸入法手感同辭典／NLP／語音合成等下游嘅純淨度，多字純漢字條目按以下四關分流（去重優先序：`proper_nouns.csv` → `word.csv` → `phrase.csv` → `lettered.csv` → `fragment.csv`）：

- **第 0 關（準入前篩選）**：單字／基礎詞頻失衡優先靠詞頻表（`essay-cantonese.txt`）解決；在無用戶詞庫（`userdb`）下本身已排 Top-1 嘅組合唔額外收錄；唔收簡化字、白字（如 `俾人`、`唔洗`、`我地`）。
- **`word.csv`（獨立詞條）**：辭典會獨立收錄嘅單一詞彙、複合詞、四字成語、擬聲詞（例：`句末助詞`、`廣播腔`、`最新版`、`常用字`、`粵語區`）。
- **`phrase.csv`（完整短語與構式）**：句法與語義完整、可獨立成問／成答／成句或固定俗語搭配（例：`喺唔喺度`、`知唔知`、`啱唔啱`、`聽得明`、`分唔清`、`搭巴士`、`仲喺度`、`最緊要`、`㗎喇咩`）。
- **`fragment.csv`（純輸入法解碼碎片）**：非完整語言學單位，但跨多源高頻且在無 `userdb` 實測下會出現同音劫持或錯切嘅鄰接碎片，包括：
  - **左邊懸空**：以結構助詞、體貌助詞、量詞起頭（例：`嘅事`、`咗你`、`咗幾`、`個名`）
  - **右邊懸空**：停喺副詞、連詞、介詞或「主＋副」等半截位置（例：`我都`、`我想`、`佢就`、`就冇`、`都未`、`都想`、`我都想`、`呢個字`）
  - **跨邊界高頻鄰接組合**：單純為避免被冷門同音詞劫持（例：`話我`、`變咗`、`講咗`、`到咗`、`見過`、`講過`、`先係`、`我先`）
  - **灰色地帶一律優先歸 `fragment.csv`**，確保 `word.csv` 同 `phrase.csv` 保持高純度；日後若轉用 2-gram 語言模型亦可獨立驗證及淘汰。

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
