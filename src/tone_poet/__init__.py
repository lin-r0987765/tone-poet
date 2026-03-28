"""
音詩 (tone-poet) — 將中文聲調轉化為音樂旋律的創意工具

把普通話四聲的抑揚頓挫，化為可以聆聽的美妙旋律。
"""

__version__ = "0.1.0"

from tone_poet.analyzer import ToneAnalyzer
from tone_poet.composer import MelodyComposer
from tone_poet.scales import ScaleLibrary
from tone_poet.visualizer import ToneVisualizer
from tone_poet.matcher import ToneMatcher


class TonePoet:
    """音詩主介面：整合分析、作曲、視覺化等功能。"""

    def __init__(self, scale_name: str = "pentatonic"):
        self.analyzer = ToneAnalyzer()
        self.scale_library = ScaleLibrary()
        self.composer = MelodyComposer(self.scale_library, scale_name)
        self.visualizer = ToneVisualizer()
        self.matcher = ToneMatcher(self.analyzer)

    def analyze(self, text: str) -> list[dict]:
        """分析文字中每個漢字的聲調。"""
        return self.analyzer.analyze(text)

    def compose(
        self,
        text: str,
        output: str = "output.mid",
        scale: str | None = None,
        bpm: int = 120,
    ) -> str:
        """將文字轉為 MIDI 旋律。回傳輸出檔案路徑。"""
        if scale:
            self.composer.set_scale(scale)
        tone_data = self.analyzer.analyze(text)
        return self.composer.generate(tone_data, output=output, bpm=bpm)

    def visualize(self, text: str) -> str:
        """在終端機中視覺化聲調起伏。回傳 ASCII 圖形字串。"""
        tone_data = self.analyzer.analyze(text)
        return self.visualizer.render(tone_data)

    def match(self, pattern: list[int], top_n: int = 10) -> list[str]:
        """根據聲調模式反向查找匹配的詩句。"""
        return self.matcher.find_matches(pattern, top_n=top_n)

    @property
    def available_scales(self) -> list[str]:
        """列出所有可用的音階。"""
        return self.scale_library.list_scales()
