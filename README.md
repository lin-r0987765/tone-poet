# 🎵 音詩 (tone-poet)

> 將中文的聲調之美，轉化為音樂的旋律之詩

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 這是什麼？

你有沒有想過，中文其實是一種「會唱歌的語言」？

普通話有四個聲調——陰平（ˉ）、陽平（ˊ）、上聲（ˇ）、去聲（ˋ）——每個字天生就帶著音高的起伏。**tone-poet** 捕捉這份語言中的音樂性，將中文文字轉化為真正可以聆聽的旋律。

```
輸入：「明月幾時有，把酒問青天」

聲調：  ˊ  ˋ  ˇ  ˊ  ˇ   ˇ  ˇ  ˋ  ˉ  ˉ

旋律：  ♪ RE MI DO RE DO | DO DO MI SOL SOL ♪
```

## ✨ 功能特色

### 🎼 文字轉旋律
輸入任意中文文字，自動分析每個字的聲調，依據可自訂的音階映射規則，生成 MIDI 音樂檔案。

### 🔄 旋律配詞（反向匹配）
給定一段旋律的音高模式，從詞庫中找出聲調完美吻合的中文詩句或詞組——作詞、填詞的靈感神器。

### 🎨 多種音階風格
內建多種音階映射，讓同一段文字呈現截然不同的音樂風格：

| 風格 | 音階 | 適合 |
|------|------|------|
| 古典 | 宮商角徵羽（五聲音階） | 古詩詞、典雅氛圍 |
| 現代 | 自然大調 | 現代散文、日常對話 |
| 憂鬱 | 自然小調 | 感傷的文字 |
| 藍調 | 藍調音階 | 爵士風格 |
| 日式 | 都節音階 | 東洋風情 |

### 📊 聲調視覺化
在終端機中以 ASCII 圖形呈現文字的聲調起伏：

```
明 月 幾 時 有 ， 把 酒 問 青 天
 ╱╲     ╱╲        ╱╲
╱  ╲   ╱  ╲      ╱  ╲
    ╲ ╱    ╲    ╱    ╲╱╲
     ╳      ╲  ╱        ──────
    ╱ ╲      ╲╱
```

### 🧩 可擴展架構
模組化設計，輕鬆新增自訂音階、節奏模式、或輸出格式。

## 🚀 安裝

```bash
pip install tone-poet
```

或從原始碼安裝：

```bash
git clone https://github.com/lin-r0987765/tone-poet.git
cd tone-poet
pip install -e .
```

## 📖 使用方式

### 命令列介面

```bash
# 基本用法：將文字轉為 MIDI
tone-poet compose "床前明月光，疑是地上霜"

# 指定音階風格
tone-poet compose "大江東去浪淘盡" --scale pentatonic

# 指定輸出檔案與 BPM
tone-poet compose "春眠不覺曉" --output spring.mid --bpm 80

# 視覺化聲調
tone-poet visualize "飛流直下三千尺，疑是銀河落九天"

# 反向匹配：尋找符合旋律模式的詩句
tone-poet match --pattern "2,4,3,2,3"

# 分析文字的聲調資訊
tone-poet analyze "天地玄黃宇宙洪荒"
```

### Python API

```python
from tone_poet import TonePoet

poet = TonePoet()

# 取得聲調資訊
tones = poet.analyze("明月幾時有")
# [{'char': '明', 'pinyin': 'míng', 'tone': 2}, ...]

# 生成 MIDI
poet.compose("床前明月光", output="moonlight.mid", scale="pentatonic")

# 視覺化
poet.visualize("大漠孤煙直，長河落日圓")
```

## 🏗️ 專案結構

```
tone-poet/
├── src/
│   └── tone_poet/
│       ├── __init__.py        # 套件入口
│       ├── analyzer.py        # 聲調分析引擎
│       ├── composer.py        # MIDI 旋律生成器
│       ├── scales.py          # 音階定義與映射
│       ├── visualizer.py      # 終端機聲調視覺化
│       ├── matcher.py         # 反向旋律配詞
│       └── cli.py             # 命令列介面
├── tests/
│   ├── test_analyzer.py       # 分析器測試
│   ├── test_composer.py       # 生成器測試
│   └── test_scales.py         # 音階測試
├── examples/
│   └── demo.py                # 使用範例
├── pyproject.toml
├── LICENSE
└── README.md
```

## 🎯 未來規劃（Roadmap）

- [ ] **v0.2** — 支援粵語（九聲六調）聲調映射
- [ ] **v0.3** — 節奏引擎：根據標點符號與句式自動生成節奏
- [ ] **v0.4** — WAV / MP3 直接輸出（不需另裝 MIDI 播放器）
- [ ] **v0.5** — 互動式 TUI 模式：即時輸入、即時播放
- [ ] **v0.6** — 多聲部和弦：用聲調生成和弦進行
- [ ] **v1.0** — Web 介面 + API 服務

## 🤝 貢獻

歡迎各種形式的貢獻！無論是回報問題、建議功能、或提交 Pull Request。

## 📄 授權

本專案採用 [MIT 授權](LICENSE)。
