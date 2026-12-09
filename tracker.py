from datetime import datetime
import json
from pathlib import Path
import sys

DATA_FILE = Path(__file__).parent / "records.json"


def load_records() -> list[dict]:
    if not DATA_FILE.exists():
        return []
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def save_records(records: list[dict]) -> None:
    DATA_FILE.write_text(
        json.dumps(records, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def add_record(category: str, note: str, minutes: int) -> None:
    records = load_records()
    records.append({
        "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "category": category.strip(),
        "note": note.strip(),
        "minutes": minutes,
    })
    save_records(records)
    print(f"已保存: [{category}] {note} ({minutes} 分钟)")


def show_summary() -> None:
    records = load_records()
    if not records:
        print("暂无记录。")
        return

    print("\n=== 最近记录 ===")
    for idx, item in enumerate(records[-10:], start=1):
        print(f"{idx}. [{item['time']}] ({item['category']}) {item['note']} - {item['minutes']} 分钟")

    total_minutes = sum(item["minutes"] for item in records)
    print(f"\n累计条数: {len(records)} 条 | 累计时长: {total_minutes} 分钟")


def main() -> None:
    print(f"当前 Python 路径: {sys.executable}")
    while True:
        print("\n1. 添加记录  2. 查看汇总  3. 退出。")
        choice = input("请选择操作 (1/2/3): ").strip()
        if choice == "1":
            category = input("类别（如 编码 / 运动 / 阅读）: ").strip() or "通用"
            note = input("内容简述: ").strip()
            raw_min = input("耗时（分钟，默认 30）: ").strip()
            minutes = int(raw_min) if raw_min.isdigit() else 30
            if note:
                add_record(category, note, minutes)
            else:
                print("内容不能为空。")
        elif choice == "2":
            show_summary()
        elif choice == "3":
            print("已退出。")
            break
        else:
            print("请输入 1、2 或 3 test2")


if __name__ == "__main__":
    main()
