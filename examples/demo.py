#!/usr/bin/env python3
"""
tone-poet 使用範例

展示主要功能：分析、作曲、視覺化、配詞。
"""

from tone_poet import TonePoet


def main():
    poet = TonePoet()

    # ── 1. 聲調分析 ─────────────────────────
    print("═" * 50)
    print("  📝 聲調分析")
    print("═" * 50)

    text = "床前明月光，疑是地上霜"
    tone_data = poet.analyze(text)

    for entry in tone_data:
        print(f"  {entry['char']}  {entry['pinyin']:8s}  {entry['tone_mark']} {entry['tone_name']}")

    # ── 2. 聲調視覺化 ────────────────────────
    print()
    print("═" * 50)
    print("  📊 聲調視覺化")
    print("═" * 50)

    print(poet.visualize("明月幾時有"))
    print()

    # 輪廓模式
    print("  輪廓模式：")
    print(" ", poet.visualizer.render_contour(poet.analyze("春眠不覺曉")))
    print()

    # ── 3. 生成旋律 ──────────────────────────
    print("═" * 50)
    print("  🎵 生成 MIDI 旋律")
    print("═" * 50)

    output = poet.compose("床前明月光", output="demo_output.mid", scale="pentatonic", bpm=90)
    print(f"  已生成：{output}")

    # 預覽音符
    notes = poet.composer.preview_notes(poet.analyze("床前明月光"))
    for note in notes:
        print(f"  {note['char']} → {note['note_name']} ({note['duration']:.2f}拍)")

    # ── 4. 列出音階 ──────────────────────────
    print()
    print("═" * 50)
    print("  🎼 可用音階")
    print("═" * 50)

    for info in poet.scale_library.get_all_info():
        print(f"  {info['name']:12s} — {info['display_name']}")

    # ── 5. 反向配詞 ──────────────────────────
    print()
    print("═" * 50)
    print("  🔍 反向配詞（聲調模式 [2, 4, 3, 2, 1]）")
    print("═" * 50)

    results = poet.match([2, 4, 3, 2, 1], top_n=5)
    for r in results:
        print(f"  {r['phrase']:12s}  聲調: {r['tones']}  相似度: {r['score']:.1%}")

    print()
    print("完成！🎉")


if __name__ == "__main__":
    main()
