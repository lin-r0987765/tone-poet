"""聲調分析器測試。"""

import pytest
from tone_poet.analyzer import ToneAnalyzer


@pytest.fixture
def analyzer():
    return ToneAnalyzer()


class TestIsChineseChar:
    def test_chinese_characters(self):
        assert ToneAnalyzer.is_chinese_char("中")
        assert ToneAnalyzer.is_chinese_char("文")
        assert ToneAnalyzer.is_chinese_char("龍")

    def test_non_chinese_characters(self):
        assert not ToneAnalyzer.is_chinese_char("a")
        assert not ToneAnalyzer.is_chinese_char("1")
        assert not ToneAnalyzer.is_chinese_char("，")
        assert not ToneAnalyzer.is_chinese_char(" ")


class TestAnalyze:
    def test_basic_analysis(self, analyzer):
        result = analyzer.analyze("天")
        assert len(result) == 1
        assert result[0]["char"] == "天"
        assert result[0]["tone"] == 1
        assert "pinyin" in result[0]

    def test_multiple_characters(self, analyzer):
        result = analyzer.analyze("中文")
        assert len(result) == 2
        assert result[0]["char"] == "中"
        assert result[1]["char"] == "文"

    def test_filters_non_chinese(self, analyzer):
        result = analyzer.analyze("hello 你好 world")
        assert len(result) == 2
        assert result[0]["char"] == "你"
        assert result[1]["char"] == "好"

    def test_empty_string(self, analyzer):
        result = analyzer.analyze("")
        assert result == []

    def test_no_chinese(self, analyzer):
        result = analyzer.analyze("hello world 123")
        assert result == []

    def test_punctuation_filtered(self, analyzer):
        result = analyzer.analyze("你好，世界！")
        assert len(result) == 4

    def test_tone_fields_present(self, analyzer):
        result = analyzer.analyze("明")
        entry = result[0]
        assert "char" in entry
        assert "pinyin" in entry
        assert "tone" in entry
        assert "tone_name" in entry
        assert "tone_mark" in entry


class TestGetToneSequence:
    def test_basic_sequence(self, analyzer):
        seq = analyzer.get_tone_sequence("天地")
        assert isinstance(seq, list)
        assert len(seq) == 2
        assert all(isinstance(t, int) for t in seq)

    def test_empty(self, analyzer):
        assert analyzer.get_tone_sequence("") == []


class TestGetToneSummary:
    def test_summary_structure(self, analyzer):
        summary = analyzer.get_tone_summary("床前明月光")
        assert "total_chars" in summary
        assert "tone_counts" in summary
        assert "tone_distribution" in summary
        assert "sequence" in summary
        assert summary["total_chars"] == 5

    def test_summary_counts(self, analyzer):
        summary = analyzer.get_tone_summary("天天天")
        assert summary["total_chars"] == 3
        assert summary["tone_counts"][1] == 3
