"""旋律生成器測試。"""

import os
import tempfile

import pytest
from tone_poet.analyzer import ToneAnalyzer
from tone_poet.composer import MelodyComposer
from tone_poet.scales import ScaleLibrary


@pytest.fixture
def composer():
    lib = ScaleLibrary()
    return MelodyComposer(lib)


@pytest.fixture
def analyzer():
    return ToneAnalyzer()


class TestMelodyComposer:
    def test_generate_creates_file(self, composer, analyzer):
        tone_data = analyzer.analyze("明月光")
        with tempfile.NamedTemporaryFile(suffix=".mid", delete=False) as f:
            output = f.name
        try:
            result = composer.generate(tone_data, output=output)
            assert os.path.exists(result)
            assert os.path.getsize(result) > 0
        finally:
            os.unlink(output)

    def test_generate_empty_raises(self, composer):
        with pytest.raises(ValueError, match="聲調資料為空"):
            composer.generate([])

    def test_set_scale(self, composer):
        composer.set_scale("major")
        assert composer.scale_name == "major"

    def test_set_invalid_scale(self, composer):
        with pytest.raises(ValueError):
            composer.set_scale("nonexistent")

    def test_set_instrument(self, composer):
        composer.set_instrument("flute")
        assert composer.instrument == "flute"

    def test_set_invalid_instrument(self, composer):
        with pytest.raises(ValueError, match="找不到樂器"):
            composer.set_instrument("theremin")

    def test_preview_notes(self, composer, analyzer):
        tone_data = analyzer.analyze("你好")
        notes = composer.preview_notes(tone_data)
        assert len(notes) == 2
        assert "note_name" in notes[0]
        assert "pitch" in notes[0]
        assert "char" in notes[0]

    def test_different_scales_produce_different_notes(self, analyzer):
        lib = ScaleLibrary()
        tone_data = analyzer.analyze("明月光")

        composer_penta = MelodyComposer(lib, "pentatonic")
        composer_blues = MelodyComposer(lib, "blues")

        notes_penta = composer_penta.preview_notes(tone_data)
        notes_blues = composer_blues.preview_notes(tone_data)

        # 至少有些音符應該不同
        pitches_penta = [n["pitch"] for n in notes_penta]
        pitches_blues = [n["pitch"] for n in notes_blues]
        assert pitches_penta != pitches_blues
