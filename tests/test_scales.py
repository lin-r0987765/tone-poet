"""音階測試。"""

import pytest
from tone_poet.scales import Scale, ScaleLibrary


@pytest.fixture
def library():
    return ScaleLibrary()


class TestScaleLibrary:
    def test_builtin_scales_exist(self, library):
        scales = library.list_scales()
        assert "pentatonic" in scales
        assert "major" in scales
        assert "minor" in scales
        assert "blues" in scales
        assert "miyako" in scales
        assert "wholetone" in scales

    def test_get_scale(self, library):
        scale = library.get("pentatonic")
        assert scale.name == "pentatonic"
        assert len(scale.tone_intervals) == 5
        assert len(scale.scale_degrees) > 0

    def test_get_nonexistent_raises(self, library):
        with pytest.raises(ValueError, match="找不到音階"):
            library.get("nonexistent")

    def test_register_custom_scale(self, library):
        custom = Scale(
            name="test_scale",
            display_name="測試音階",
            description="僅供測試",
            tone_intervals=[0, 12, 7, 5, 3],
            scale_degrees=[0, 3, 5, 7],
        )
        library.register(custom)
        assert "test_scale" in library.list_scales()
        assert library.get("test_scale").display_name == "測試音階"

    def test_tone_to_midi_note(self, library):
        # 一聲在五聲音階中應為 root + 12（高八度）
        note = library.tone_to_midi_note(1, "pentatonic", root_note=60)
        assert note == 72  # C4 + 12 = C5

    def test_tone_to_midi_note_root(self, library):
        # 輕聲在五聲音階中應為 root + 0
        note = library.tone_to_midi_note(0, "pentatonic", root_note=60)
        assert note == 60

    def test_get_all_info(self, library):
        info = library.get_all_info()
        assert len(info) >= 6
        for item in info:
            assert "name" in item
            assert "display_name" in item
            assert "description" in item
