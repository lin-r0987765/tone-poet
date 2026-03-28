"""
反向旋律配詞

給定聲調模式，從內建詞庫中尋找聲調完全吻合或部分吻合的詩句或詞組。
"""

from tone_poet.analyzer import ToneAnalyzer


class ToneMatcher:
    """根據聲調模式尋找匹配的中文詞句。"""

    # 內建經典詩句庫（可擴充）
    BUILTIN_PHRASES = [
        "床前明月光",
        "疑是地上霜",
        "舉頭望明月",
        "低頭思故鄉",
        "春眠不覺曉",
        "處處聞啼鳥",
        "夜來風雨聲",
        "花落知多少",
        "白日依山盡",
        "黃河入海流",
        "欲窮千里目",
        "更上一層樓",
        "明月幾時有",
        "把酒問青天",
        "不知天上宮闕",
        "今夕是何年",
        "大江東去浪淘盡",
        "千古風流人物",
        "鵝鵝鵝曲項向天歌",
        "白毛浮綠水紅掌撥清波",
        "飛流直下三千尺",
        "疑是銀河落九天",
        "天地玄黃",
        "宇宙洪荒",
        "日月盈昃",
        "辰宿列張",
        "海內存知己",
        "天涯若比鄰",
        "勸君更盡一杯酒",
        "西出陽關無故人",
        "獨在異鄉為異客",
        "每逢佳節倍思親",
        "紅豆生南國",
        "春來發幾枝",
        "願君多采擷",
        "此物最相思",
        "千山鳥飛絕",
        "萬徑人蹤滅",
        "孤舟蓑笠翁",
        "獨釣寒江雪",
        "鋤禾日當午",
        "汗滴禾下土",
        "誰知盤中餐",
        "粒粒皆辛苦",
    ]

    def __init__(self, analyzer: ToneAnalyzer | None = None):
        self.analyzer = analyzer or ToneAnalyzer()
        self._phrase_cache: dict[str, list[int]] = {}
        self._build_cache()

    def _build_cache(self):
        """建立詩句的聲調快取。"""
        for phrase in self.BUILTIN_PHRASES:
            self._phrase_cache[phrase] = self.analyzer.get_tone_sequence(phrase)

    def add_phrases(self, phrases: list[str]):
        """新增自訂詞句到匹配庫。"""
        for phrase in phrases:
            if phrase not in self._phrase_cache:
                self._phrase_cache[phrase] = self.analyzer.get_tone_sequence(phrase)

    def find_matches(
        self,
        pattern: list[int],
        top_n: int = 10,
        exact: bool = False,
    ) -> list[dict]:
        """
        根據聲調模式尋找匹配的詞句。

        參數:
            pattern: 目標聲調模式（如 [2, 4, 3, 2, 3]）
            top_n: 回傳前 N 個結果
            exact: 是否要求完全匹配

        回傳:
            匹配結果列表，按相似度排序
        """
        results = []

        for phrase, tones in self._phrase_cache.items():
            if exact:
                if tones == pattern:
                    results.append({
                        "phrase": phrase,
                        "tones": tones,
                        "score": 1.0,
                    })
            else:
                score = self._similarity_score(pattern, tones)
                if score > 0:
                    results.append({
                        "phrase": phrase,
                        "tones": tones,
                        "score": round(score, 3),
                    })

        results.sort(key=lambda x: x["score"], reverse=True)
        return results[:top_n]

    def find_by_length(self, length: int) -> list[dict]:
        """根據字數尋找詞句。"""
        results = []
        for phrase, tones in self._phrase_cache.items():
            if len(tones) == length:
                results.append({
                    "phrase": phrase,
                    "tones": tones,
                })
        return results

    @staticmethod
    def _similarity_score(pattern1: list[int], pattern2: list[int]) -> float:
        """
        計算兩個聲調模式的相似度分數。

        使用基於位置的加權匹配。
        長度不同時進行滑動視窗匹配。
        """
        if not pattern1 or not pattern2:
            return 0.0

        # 長度相同：直接比對
        if len(pattern1) == len(pattern2):
            matches = sum(1 for a, b in zip(pattern1, pattern2) if a == b)
            return matches / len(pattern1)

        # 長度不同：滑動視窗，找最佳匹配
        shorter = pattern1 if len(pattern1) < len(pattern2) else pattern2
        longer = pattern1 if len(pattern1) >= len(pattern2) else pattern2

        best_score = 0.0
        for offset in range(len(longer) - len(shorter) + 1):
            window = longer[offset : offset + len(shorter)]
            matches = sum(1 for a, b in zip(shorter, window) if a == b)
            score = matches / len(shorter)
            best_score = max(best_score, score)

        # 長度差異懲罰
        length_penalty = min(len(pattern1), len(pattern2)) / max(
            len(pattern1), len(pattern2)
        )
        return best_score * length_penalty
