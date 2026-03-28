"""
命令列介面

提供 tone-poet 的 CLI 入口。
"""

import argparse
import sys
import json

from tone_poet import TonePoet


def main():
    parser = argparse.ArgumentParser(
        prog="tone-poet",
        description="音詩 — 將中文聲調轉化為音樂旋律",
    )
    subparsers = parser.add_subparsers(dest="command", help="可用指令")

    # compose 指令
    compose_parser = subparsers.add_parser("compose", help="將文字轉為 MIDI 旋律")
    compose_parser.add_argument("text", help="要轉換的中文文字")
    compose_parser.add_argument(
        "--output", "-o", default="output.mid", help="輸出檔案路徑（預設：output.mid）"
    )
    compose_parser.add_argument(
        "--scale", "-s", default="pentatonic", help="音階風格（預設：pentatonic）"
    )
    compose_parser.add_argument(
        "--bpm", "-b", type=int, default=120, help="每分鐘拍數（預設：120）"
    )
    compose_parser.add_argument(
        "--instrument", "-i", default="piano", help="MIDI 樂器（預設：piano）"
    )

    # visualize 指令
    viz_parser = subparsers.add_parser("visualize", help="視覺化文字的聲調")
    viz_parser.add_argument("text", help="要視覺化的中文文字")
    viz_parser.add_argument(
        "--mode",
        "-m",
        choices=["full", "compact", "contour"],
        default="full",
        help="視覺化模式（預設：full）",
    )

    # analyze 指令
    analyze_parser = subparsers.add_parser("analyze", help="分析文字的聲調資訊")
    analyze_parser.add_argument("text", help="要分析的中文文字")
    analyze_parser.add_argument(
        "--json", "-j", action="store_true", dest="as_json", help="以 JSON 格式輸出"
    )

    # match 指令
    match_parser = subparsers.add_parser("match", help="根據聲調模式尋找匹配詩句")
    match_parser.add_argument(
        "--pattern",
        "-p",
        required=True,
        help="聲調模式，以逗號分隔（如：2,4,3,2,3）",
    )
    match_parser.add_argument(
        "--top", "-n", type=int, default=10, help="顯示前 N 個結果（預設：10）"
    )
    match_parser.add_argument(
        "--exact", "-e", action="store_true", help="僅顯示完全匹配"
    )

    # scales 指令
    subparsers.add_parser("scales", help="列出所有可用的音階")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    poet = TonePoet()

    if args.command == "compose":
        _cmd_compose(poet, args)
    elif args.command == "visualize":
        _cmd_visualize(poet, args)
    elif args.command == "analyze":
        _cmd_analyze(poet, args)
    elif args.command == "match":
        _cmd_match(poet, args)
    elif args.command == "scales":
        _cmd_scales(poet)


def _cmd_compose(poet: TonePoet, args):
    """執行 compose 指令。"""
    try:
        poet.composer.set_instrument(args.instrument)
        output = poet.compose(
            args.text,
            output=args.output,
            scale=args.scale,
            bpm=args.bpm,
        )
        print(f"🎵 旋律已生成！")
        print(f"   檔案：{output}")
        print(f"   音階：{args.scale}")
        print(f"   BPM：{args.bpm}")
        print(f"   樂器：{args.instrument}")
        print()

        # 顯示音符預覽
        tone_data = poet.analyze(args.text)
        notes = poet.composer.preview_notes(tone_data)
        print("   音符序列：")
        for note in notes:
            print(f"   {note['char']} → {note['note_name']} ({note['duration']:.2f}拍)")

    except Exception as e:
        print(f"錯誤：{e}", file=sys.stderr)
        sys.exit(1)


def _cmd_visualize(poet: TonePoet, args):
    """執行 visualize 指令。"""
    tone_data = poet.analyze(args.text)

    if args.mode == "full":
        print(poet.visualizer.render(tone_data))
    elif args.mode == "compact":
        print(poet.visualizer.render_compact(tone_data))
    elif args.mode == "contour":
        print(poet.visualizer.render_contour(tone_data))


def _cmd_analyze(poet: TonePoet, args):
    """執行 analyze 指令。"""
    tone_data = poet.analyze(args.text)

    if args.as_json:
        print(json.dumps(tone_data, ensure_ascii=False, indent=2))
    else:
        print(f"📝 聲調分析：「{args.text}」\n")
        for entry in tone_data:
            print(
                f"   {entry['char']}  "
                f"拼音: {entry['pinyin']:8s}  "
                f"聲調: {entry['tone_mark']} {entry['tone_name']}"
            )

        # 統計
        summary = poet.analyzer.get_tone_summary(args.text)
        print(f"\n   總字數：{summary['total_chars']}")
        print(f"   聲調分佈：")
        for tone, count in summary["tone_counts"].items():
            if count > 0:
                name = poet.analyzer.TONE_NAMES.get(tone, "未知")
                pct = summary["tone_distribution"][tone] * 100
                bar = "█" * int(pct / 5)
                print(f"     {name:12s}：{count:2d} ({pct:5.1f}%) {bar}")


def _cmd_match(poet: TonePoet, args):
    """執行 match 指令。"""
    try:
        pattern = [int(x.strip()) for x in args.pattern.split(",")]
    except ValueError:
        print("錯誤：聲調模式必須是以逗號分隔的數字（如：2,4,3,2,3）", file=sys.stderr)
        sys.exit(1)

    results = poet.match(pattern, top_n=args.top)

    if not results:
        print(f"找不到匹配聲調模式 {pattern} 的詩句。")
        return

    mode_str = "完全匹配" if args.exact else "相似匹配"
    print(f"🔍 {mode_str}聲調模式 {pattern} 的結果：\n")
    for i, result in enumerate(results, 1):
        score_bar = "★" * int(result["score"] * 5)
        print(
            f"   {i:2d}. {result['phrase']}"
            f"  聲調: {result['tones']}"
            f"  相似度: {result['score']:.1%} {score_bar}"
        )


def _cmd_scales(poet: TonePoet):
    """執行 scales 指令。"""
    print("🎼 可用的音階風格：\n")
    for info in poet.scale_library.get_all_info():
        print(f"   {info['name']:12s}  {info['display_name']}")
        print(f"   {'':12s}  {info['description']}")
        print()


if __name__ == "__main__":
    main()
