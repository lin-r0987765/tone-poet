"""
終端機聲調視覺化

以 ASCII 圖形在終端機中呈現文字的聲調起伏。
"""


class ToneVisualizer:
    """在終端機中視覺化聲調。"""

    # 各聲調的音高等級（用於繪圖，越高越上面）
    # 一聲：高且平，二聲：中到高，三聲：低（先降後升），四聲：高到低
    TONE_LEVELS = {
        0: [1],           # 輕聲：低
        1: [4, 4],        # 一聲：高平
        2: [2, 3, 4],     # 二聲：上升
        3: [2, 1, 2, 3],  # 三聲：降升
        4: [4, 3, 2, 1],  # 四聲：下降
    }

    TONE_LABELS = {
        0: "·輕",
        1: "ˉ一",
        2: "ˊ二",
        3: "ˇ三",
        4: "ˋ四",
    }

    def render(self, tone_data: list[dict], width: int = 4) -> str:
        """
        將聲調資料渲染為 ASCII 圖形。

        參數:
            tone_data: 聲調分析結果
            width: 每個字佔的字元寬度

        回傳:
            ASCII 圖形字串
        """
        if not tone_data:
            return "（無資料）"

        max_level = 5
        grid_width = len(tone_data) * width
        grid = [[" " for _ in range(grid_width)] for _ in range(max_level)]

        for i, entry in enumerate(tone_data):
            tone = entry["tone"]
            levels = self.TONE_LEVELS.get(tone, [1])
            col_start = i * width

            # 在對應的行中放置標記
            step = max(1, width // len(levels))
            for j, level in enumerate(levels):
                row = max_level - level  # 反轉：高音在上
                col = col_start + j * step
                if 0 <= col < grid_width and 0 <= row < max_level:
                    grid[row][col] = "●"

            # 連接相鄰的點
            for j in range(len(levels) - 1):
                curr_level = levels[j]
                next_level = levels[j + 1]
                curr_col = col_start + j * step
                next_col = col_start + (j + 1) * step

                if curr_level < next_level:
                    # 上升
                    for c in range(curr_col + 1, next_col):
                        row = max_level - curr_level - 1
                        if 0 <= row < max_level and 0 <= c < grid_width:
                            grid[row][c] = "╱"
                elif curr_level > next_level:
                    # 下降
                    for c in range(curr_col + 1, next_col):
                        row = max_level - curr_level
                        if 0 <= row < max_level and 0 <= c < grid_width:
                            grid[row][c] = "╲"
                else:
                    # 平
                    for c in range(curr_col + 1, next_col):
                        row = max_level - curr_level
                        if 0 <= row < max_level and 0 <= c < grid_width:
                            grid[row][c] = "─"

        lines = []
        # 圖形主體
        for row in grid:
            lines.append("  │ " + "".join(row))

        # 底部分隔線
        lines.append("  └─" + "─" * grid_width)

        # 文字標籤
        char_line = "    "
        tone_line = "    "
        for entry in tone_data:
            char_line += entry["char"].ljust(width)
            tone_line += self.TONE_LABELS.get(entry["tone"], "??").ljust(width)

        lines.append(char_line)
        lines.append(tone_line)

        return "\n".join(lines)

    def render_compact(self, tone_data: list[dict]) -> str:
        """
        簡潔版的聲調視覺化。

        回傳一行式的聲調標記。
        """
        parts = []
        for entry in tone_data:
            mark = entry.get("tone_mark", "?")
            parts.append(f"{entry['char']}{mark}")
        return " ".join(parts)

    def render_contour(self, tone_data: list[dict]) -> str:
        """
        以箭頭符號表示聲調輪廓。
        """
        ARROWS = {
            0: "·",   # 輕聲
            1: "→",   # 一聲：平
            2: "↗",   # 二聲：升
            3: "↘↗",  # 三聲：降升
            4: "↘",   # 四聲：降
        }

        parts = []
        for entry in tone_data:
            arrow = ARROWS.get(entry["tone"], "?")
            parts.append(f"{entry['char']}{arrow}")
        return "  ".join(parts)
