"""
MIDI 旋律生成器

根據聲調分析結果與音階映射，生成 MIDI 音樂檔案。
"""

from midiutil import MIDIFile

from tone_poet.scales import ScaleLibrary


class MelodyComposer:
    """將聲調資料轉換為 MIDI 旋律。"""

    # MIDI 樂器編號
    INSTRUMENTS = {
        "piano": 0,
        "celesta": 8,
        "glockenspiel": 9,
        "music_box": 10,
        "vibraphone": 11,
        "marimba": 12,
        "xylophone": 13,
        "organ": 19,
        "guitar": 24,
        "harp": 46,
        "strings": 48,
        "flute": 73,
        "shakuhachi": 77,
        "guzheng": 107,
    }

    def __init__(
        self,
        scale_library: ScaleLibrary,
        scale_name: str = "pentatonic",
        root_note: int = 60,
        instrument: str = "piano",
    ):
        self.scale_library = scale_library
        self.scale_name = scale_name
        self.root_note = root_note
        self.instrument = instrument

    def set_scale(self, scale_name: str):
        """設定音階。"""
        # 驗證音階是否存在
        self.scale_library.get(scale_name)
        self.scale_name = scale_name

    def set_instrument(self, instrument: str):
        """設定 MIDI 樂器。"""
        if instrument not in self.INSTRUMENTS:
            available = ", ".join(self.INSTRUMENTS.keys())
            raise ValueError(f"找不到樂器 '{instrument}'。可用樂器：{available}")
        self.instrument = instrument

    def generate(
        self,
        tone_data: list[dict],
        output: str = "output.mid",
        bpm: int = 120,
        note_duration: float = 1.0,
        volume: int = 100,
    ) -> str:
        """
        根據聲調資料生成 MIDI 檔案。

        參數:
            tone_data: 聲調分析結果（來自 ToneAnalyzer.analyze）
            output: 輸出檔案路徑
            bpm: 每分鐘拍數
            note_duration: 每個音符的時值（拍）
            volume: 音量 (0-127)

        回傳:
            輸出檔案路徑
        """
        if not tone_data:
            raise ValueError("聲調資料為空，無法生成旋律。")

        midi = MIDIFile(1)  # 單軌
        track = 0
        channel = 0
        time = 0.0

        midi.addTempo(track, 0, bpm)
        midi.addProgramChange(
            track, channel, 0, self.INSTRUMENTS.get(self.instrument, 0)
        )

        notes = self._tone_data_to_notes(tone_data)

        for note_info in notes:
            midi.addNote(
                track,
                channel,
                note_info["pitch"],
                time,
                note_info["duration"],
                volume,
            )
            time += note_info["duration"]

        with open(output, "wb") as f:
            midi.writeFile(f)

        return output

    def _tone_data_to_notes(
        self, tone_data: list[dict], base_duration: float = 1.0
    ) -> list[dict]:
        """
        將聲調資料轉換為音符序列。

        聲調到節奏的映射：
        - 一聲（平）：標準時值
        - 二聲（升）：稍短，帶有上行感
        - 三聲（降升）：較長，表現轉折
        - 四聲（降）：稍短，帶有下行感
        - 輕聲：最短
        """
        duration_map = {
            0: base_duration * 0.5,   # 輕聲：短促
            1: base_duration,          # 一聲：標準
            2: base_duration * 0.75,   # 二聲：略短
            3: base_duration * 1.25,   # 三聲：較長
            4: base_duration * 0.75,   # 四聲：略短
        }

        notes = []
        for entry in tone_data:
            tone = entry["tone"]
            pitch = self.scale_library.tone_to_midi_note(
                tone, self.scale_name, self.root_note
            )
            duration = duration_map.get(tone, base_duration)

            notes.append({
                "char": entry["char"],
                "pitch": pitch,
                "duration": duration,
                "tone": tone,
            })

        return notes

    def preview_notes(self, tone_data: list[dict]) -> list[dict]:
        """
        預覽音符序列（不生成檔案）。

        回傳帶有音符名稱的資訊列表。
        """
        NOTE_NAMES = [
            "C", "C#", "D", "D#", "E", "F",
            "F#", "G", "G#", "A", "A#", "B",
        ]

        notes = self._tone_data_to_notes(tone_data)
        result = []

        for note in notes:
            pitch = note["pitch"]
            octave = (pitch // 12) - 1
            name = NOTE_NAMES[pitch % 12]
            result.append({
                **note,
                "note_name": f"{name}{octave}",
            })

        return result
