"""
音階定義與映射

定義各種音階風格，將聲調（1-4）映射到 MIDI 音高。
"""

from dataclasses import dataclass, field


@dataclass
class Scale:
    """音階定義。"""
    name: str
    display_name: str
    description: str
    # 各聲調對應的音程偏移（相對於根音，以半音為單位）
    # 索引 0 = 輕聲, 1 = 一聲, 2 = 二聲, 3 = 三聲, 4 = 四聲
    tone_intervals: list[int] = field(default_factory=list)
    # 音階的完整音程（用於旋律裝飾）
    scale_degrees: list[int] = field(default_factory=list)


class ScaleLibrary:
    """音階庫：管理所有可用的音階映射。"""

    def __init__(self):
        self._scales: dict[str, Scale] = {}
        self._register_builtin_scales()

    def _register_builtin_scales(self):
        """註冊內建音階。"""

        # 五聲音階（宮商角徵羽）— 最適合中國古典詩詞
        self.register(Scale(
            name="pentatonic",
            display_name="五聲音階（宮商角徵羽）",
            description="中國傳統五聲音階，古典優雅",
            tone_intervals=[0, 12, 7, 0, 9],  # 輕=根, 1聲=高八度, 2聲=五度, 3聲=根, 4聲=六度
            scale_degrees=[0, 2, 4, 7, 9],    # C D E G A
        ))

        # 自然大調
        self.register(Scale(
            name="major",
            display_name="自然大調",
            description="明亮愉快的大調音階",
            tone_intervals=[0, 12, 7, 3, 5],
            scale_degrees=[0, 2, 4, 5, 7, 9, 11],
        ))

        # 自然小調
        self.register(Scale(
            name="minor",
            display_name="自然小調",
            description="柔和哀愁的小調音階",
            tone_intervals=[0, 12, 7, 3, 5],
            scale_degrees=[0, 2, 3, 5, 7, 8, 10],
        ))

        # 藍調音階
        self.register(Scale(
            name="blues",
            display_name="藍調音階",
            description="帶有藍調風味的音階",
            tone_intervals=[0, 10, 7, 3, 5],
            scale_degrees=[0, 3, 5, 6, 7, 10],
        ))

        # 都節音階（日本傳統）
        self.register(Scale(
            name="miyako",
            display_name="都節音階",
            description="日本傳統音階，帶有東洋風情",
            tone_intervals=[0, 12, 7, 1, 5],
            scale_degrees=[0, 1, 5, 7, 8],
        ))

        # 全音音階
        self.register(Scale(
            name="wholetone",
            display_name="全音音階",
            description="夢幻飄渺的全音音階",
            tone_intervals=[0, 12, 8, 2, 6],
            scale_degrees=[0, 2, 4, 6, 8, 10],
        ))

    def register(self, scale: Scale):
        """註冊新的音階。"""
        self._scales[scale.name] = scale

    def get(self, name: str) -> Scale:
        """取得指定名稱的音階。"""
        if name not in self._scales:
            available = ", ".join(self._scales.keys())
            raise ValueError(f"找不到音階 '{name}'。可用的音階：{available}")
        return self._scales[name]

    def list_scales(self) -> list[str]:
        """列出所有可用的音階名稱。"""
        return list(self._scales.keys())

    def get_all_info(self) -> list[dict]:
        """取得所有音階的詳細資訊。"""
        return [
            {
                "name": s.name,
                "display_name": s.display_name,
                "description": s.description,
            }
            for s in self._scales.values()
        ]

    def tone_to_midi_note(
        self, tone: int, scale_name: str, root_note: int = 60
    ) -> int:
        """
        將聲調數字轉換為 MIDI 音高。

        參數:
            tone: 聲調數字 (0-4)
            scale_name: 音階名稱
            root_note: 根音的 MIDI 編號（預設 60 = C4）

        回傳:
            MIDI 音高數字
        """
        scale = self.get(scale_name)
        interval = scale.tone_intervals[tone] if tone < len(scale.tone_intervals) else 0
        return root_note + interval
