"""
聲調分析引擎

使用 pypinyin 將漢字轉換為拼音，並提取聲調資訊。
"""

import re
from pypinyin import pinyin, Style


class ToneAnalyzer:
    """分析中文文字的聲調。"""

    # 聲調名稱對照
    TONE_NAMES = {
        0: "輕聲",
        1: "陰平（一聲）",
        2: "陽平（二聲）",
        3: "上聲（三聲）",
        4: "去聲（四聲）",
    }

    # 聲調符號
    TONE_MARKS = {
        0: "·",
        1: "ˉ",
        2: "ˊ",
        3: "ˇ",
        4: "ˋ",
    }

    @staticmethod
    def is_chinese_char(char: str) -> bool:
        """判斷是否為漢字。"""
        cp = ord(char)
        return (
            (0x4E00 <= cp <= 0x9FFF)       # CJK 統一漢字
            or (0x3400 <= cp <= 0x4DBF)    # CJK 擴展 A
            or (0x20000 <= cp <= 0x2A6DF)  # CJK 擴展 B
            or (0xF900 <= cp <= 0xFAFF)    # CJK 相容漢字
        )

    def analyze(self, text: str) -> list[dict]:
        """
        分析文字中每個漢字的聲調。

        參數:
            text: 包含中文的字串

        回傳:
            字典列表，每個字典包含:
            - char: 原始漢字
            - pinyin: 帶聲調的拼音
            - tone: 聲調數字 (1-4, 0 為輕聲)
            - tone_name: 聲調名稱
            - tone_mark: 聲調符號
        """
        results = []

        for char in text:
            if not self.is_chinese_char(char):
                continue

            # 取得帶聲調的拼音
            py_with_tone = pinyin(char, style=Style.TONE)[0][0]
            # 取得聲調數字
            tone_number = pinyin(char, style=Style.TONE3)[0][0]

            # 提取聲調數字
            tone = self._extract_tone_number(tone_number)

            results.append({
                "char": char,
                "pinyin": py_with_tone,
                "tone": tone,
                "tone_name": self.TONE_NAMES.get(tone, "未知"),
                "tone_mark": self.TONE_MARKS.get(tone, "?"),
            })

        return results

    def get_tone_sequence(self, text: str) -> list[int]:
        """
        取得文字的聲調序列（僅數字）。

        參數:
            text: 包含中文的字串

        回傳:
            聲調數字列表
        """
        return [entry["tone"] for entry in self.analyze(text)]

    def get_tone_summary(self, text: str) -> dict:
        """
        取得文字的聲調統計摘要。

        參數:
            text: 包含中文的字串

        回傳:
            包含統計資訊的字典
        """
        tone_data = self.analyze(text)
        tone_counts = {0: 0, 1: 0, 2: 0, 3: 0, 4: 0}

        for entry in tone_data:
            tone_counts[entry["tone"]] += 1

        total = len(tone_data)
        return {
            "total_chars": total,
            "tone_counts": tone_counts,
            "tone_distribution": {
                k: round(v / total, 3) if total > 0 else 0
                for k, v in tone_counts.items()
            },
            "sequence": [e["tone"] for e in tone_data],
        }

    @staticmethod
    def _extract_tone_number(tone_str: str) -> int:
        """從拼音字串中提取聲調數字。"""
        match = re.search(r"(\d)$", tone_str)
        if match:
            return int(match.group(1))
        return 0  # 輕聲
