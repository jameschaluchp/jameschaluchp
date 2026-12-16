import datetime
import math
import re
from pathlib import Path

README_PATH = Path(__file__).resolve().parents[2] / "README.md"

PHASES = [
    ("🌑", "朔月", "new moon"),
    ("🌒", "蛾眉月", "waxing crescent"),
    ("🌓", "上弦月", "first quarter"),
    ("🌔", "盈凸月", "waxing gibbous"),
    ("🌕", "望月", "full moon"),
    ("🌖", "亏凸月", "waning gibbous"),
    ("🌗", "下弦月", "last quarter"),
    ("🌘", "残月", "waning crescent"),
]

NOTES = [
    ("主线可以等，好玩的不能等", "(・_・)ノ"),
    ("灵感总在不该来的时候敲门", "(・ω・)ﾉ"),
    ("某处的小灯正安静地亮着", "(｡•̀ᴗ-)✧"),
    ("比起标准答案，更爱意外发现", "( ˘ω˘ )"),
    ("先动手试试，结果交给明天", "(*・ω・)ﾉ"),
    ("今天适合点开一个奇怪的新坑", "(´∀`)ノ"),
    ("好奇心 > 一切计划", "(・_・)✧"),
]

def current_moon(now_utc: datetime.datetime):
    epoch = datetime.datetime(2000, 1, 6, 18, 14, tzinfo=datetime.timezone.utc)
    synodic = 29.53058867
    days = (now_utc - epoch).total_seconds() / 86400.0
    age = days % synodic
    frac = age / synodic
    illum = int(round((1 - math.cos(2 * math.pi * frac)) * 50))
    idx = int((frac * 8 + 0.5)) % 8
    emoji, jp, en = PHASES[idx]
    return emoji, jp, en, illum

def main():
    # Use UTC+7 (Bangkok midnight) for daily flavor
    tz_bkk = datetime.timezone(datetime.timedelta(hours=7))
    now_utc = datetime.datetime.now(datetime.timezone.utc)
    now_local = now_utc.astimezone(tz_bkk)

    emoji, jp, en, illum = current_moon(now_utc)
    note, kaomoji = NOTES[now_local.timetuple().tm_yday % len(NOTES)]
    date_str = now_local.strftime("%Y.%m.%d")

    block = (
        "<!-- MOON:START -->\n"
        '<p align="center">\n'
        f"  <sub>{emoji} <b>{jp}</b> · {en} ({illum}%) &nbsp;·&nbsp; {date_str} &nbsp;·&nbsp; {note} {kaomoji}</sub>\n"
        "</p>\n"
        "<!-- MOON:END -->"
    )

    text = README_PATH.read_text(encoding="utf-8")
    updated, count = re.subn(
        r"<!-- MOON:START -->.*?<!-- MOON:END -->",
        block,
        text,
        flags=re.DOTALL,
    )
    if count != 1:
        raise RuntimeError(f"Expected 1 MOON marker block in README.md, found {count}")
    README_PATH.write_text(updated, encoding="utf-8", newline="\n")
    print(f"Updated moon block: {emoji} {jp} ({en}, {illum}%) - {date_str}")

if __name__ == "__main__":
    main()
