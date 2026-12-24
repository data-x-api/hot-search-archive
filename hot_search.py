#!/usr/bin/env python3
"""查微博、抖音、知乎、B 站、快手哪天的热搜是什么，某个话题哪天上过榜。

    hot-search-archive 微博 2026-12-24           那天的整张榜
    hot-search-archive 微博 --search 考研         哪几天上过榜，最高第几
    hot-search-archive 全部 --from 2026-12-18 --csv week.csv
    hot-search-archive 知乎 now                   现在的榜（要 Key，$0.002 一次）

历史来自 https://github.com/data-x-api/hot-search-archive 的公开存档，免费，不用 Key。Python 3.9+，只用标准库。
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import os
import re
import sys
import uuid
from datetime import date, datetime, timedelta, timezone
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener, urlopen

__version__ = "0.1.0"
SOURCE = "gh-hot-search-archive"
SIGN_UP = f"https://dataxapi.com/zh/signin/?button={SOURCE}"
PLACES = [  # 先 GitHub，打不开再换 jsDelivr
    "https://raw.githubusercontent.com/data-x-api/hot-search-archive/main/data/",
    "https://cdn.jsdelivr.net/gh/data-x-api/hot-search-archive@main/data/",
]
BOARDS = {"weibo": "微博热搜", "douyin": "抖音热搜", "zhihu": "知乎热榜", "bilibili": "B站热搜", "kuaishou": "快手热榜"}
NAMES = {"微博": "weibo", "抖音": "douyin", "知乎": "zhihu", "b站": "bilibili", "哔哩哔哩": "bilibili", "快手": "kuaishou"}
FIRST = date(2026, 10, 17)
FIELDS = ["platform", "date", "topic", "best_rank", "peak_heat", "first_seen", "last_seen", "times_seen", "readings"]


class Stay(HTTPRedirectHandler):
    """带着 Key 的请求不跟跳转：urllib 跳到别的域名也会带着它。"""

    def redirect_request(self, *_):
        return None


def fail(message: str) -> None:
    sys.exit(message)


def get(path: str) -> str | None:
    """存档里的一个文件；这个月还没有数据是 None。"""
    folder = os.environ.get("HOT_SEARCH_DATA")  # 克隆了仓库的，指到它的 data 文件夹，不用联网
    if folder:
        try:
            with open(os.path.join(folder, path), encoding="utf-8") as file:
                return file.read()
        except FileNotFoundError:
            return None
    reasons, missing = [], False
    for place in PLACES:
        try:
            with urlopen(Request(place + path, headers={"User-Agent": SOURCE}), timeout=30) as answer:
                return answer.read().decode("utf-8")
        except HTTPError as error:
            missing = missing or error.code == 404
            reasons.append(f"HTTP {error.code}")
        except (URLError, OSError) as error:
            reasons.append(str(error))
    if missing:
        return None
    fail(f"下载不了存档：{'；'.join(reasons)}。可以克隆仓库，再设 HOT_SEARCH_DATA=<仓库>/data")


def months(start: date, end: date) -> list[str]:
    out, each = [], start.replace(day=1)
    while each <= end:
        out.append(f"{each:%Y-%m}")
        each = (each + timedelta(days=32)).replace(day=1)
    return out


def history(boards: list[str], start: date, end: date) -> list[dict]:
    rows = []
    for board in boards:
        for month in months(start, end):
            text = get(f"{board}/{month}.csv")
            for row in csv.DictReader(io.StringIO(text or "")):
                if start.isoformat() <= row["date"] <= end.isoformat():
                    rows.append({"platform": board, **row})
    return rows


def now(boards: list[str]) -> None:
    key = os.environ.get("DATAXAPI_API_KEY", "").strip()
    if not key:
        fail(f"查现在的榜要一把 Key，放进环境变量 DATAXAPI_API_KEY。注册就有免费试用，不用绑卡：{SIGN_UP}")
    for board in boards:
        request = Request(f"https://api.dataxapi.com/v1/{board}/trends/list", headers={"Authorization": f"Bearer {key}", "User-Agent": SOURCE, "X-Source": SOURCE, "Idempotency-Key": str(uuid.uuid4())})
        try:
            with build_opener(Stay).open(request, timeout=60) as answer:
                body = json.load(answer)
        except HTTPError as error:
            try:
                message = json.load(error).get("message_zh")
            except (OSError, ValueError):
                message = None
            fail(f"{BOARDS[board]}：{message or f'HTTP {error.code}'}")
        except (URLError, OSError) as error:
            fail(f"{BOARDS[board]}：连不上，{error}")
        print(f"\n{BOARDS[board]}，{datetime.now(timezone(timedelta(hours=8))):%Y-%m-%d %H:%M}（北京时间），花了 ${body['meta']['billing']['amount']}")
        for place, item in enumerate(body["data"]["items"], 1):
            print(f"{item.get('rank') or place:>3}  {item['name']}  {item.get('heat') or ''}")


def day(text: str) -> date:
    today = datetime.now(timezone(timedelta(hours=8))).date()
    if text in ("昨天", "yesterday"):
        return today - timedelta(days=1)
    try:
        return date(*map(int, re.fullmatch(r"(\d{4})[-/年.](\d{1,2})[-/月.](\d{1,2})日?", text).groups()))
    except (AttributeError, ValueError):
        raise argparse.ArgumentTypeError(f"日期写成 2026-12-24 这样：{text}") from None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="hot-search-archive", description="查微博、抖音、知乎、B 站、快手的历史热搜。历史免费，不用 Key。")
    parser.add_argument("platform", help="微博、抖音、知乎、B站、快手，或“全部”；也可以写 weibo、douyin、zhihu、bilibili、kuaishou、all")
    parser.add_argument("when", nargs="?", help="哪一天，如 2026-12-24 或 昨天；now 是现在的榜（要 Key）")
    parser.add_argument("--search", metavar="词", help="只要话题里有这个词的")
    parser.add_argument("--from", dest="start", type=day, metavar="日期", help="从哪天起")
    parser.add_argument("--to", dest="end", type=day, metavar="日期", help="到哪天止，不写是昨天")
    parser.add_argument("--csv", metavar="文件", help="存成 CSV，Excel 能直接打开")
    parser.add_argument("--version", action="version", version=__version__)
    options = parser.parse_args(argv)
    name = options.platform.strip().lower()
    boards = list(BOARDS) if name in ("全部", "all") else [NAMES.get(name, name)]
    if boards[0] not in BOARDS:
        parser.error(f"没有这个榜：{options.platform}。有 微博、抖音、知乎、B站、快手")
    if options.when in ("now", "现在"):
        now(boards)
        return 0
    yesterday = day("昨天")
    try:
        one = day(options.when) if options.when else None
    except argparse.ArgumentTypeError as error:
        parser.error(str(error))
    end = one or options.end or yesterday
    start = one or options.start or (FIRST if options.search else end)
    if end < start:
        parser.error("--from 比 --to 晚")
    if end < FIRST:
        parser.error(f"存档从 {FIRST} 开始")
    rows = [row for row in history(boards, max(start, FIRST), end) if not options.search or options.search.lower() in row["topic"].lower()]
    if options.csv:
        with open(options.csv, "w", encoding="utf-8-sig", newline="") as file:
            sheet = csv.DictWriter(file, FIELDS)
            sheet.writeheader()
            # = + - @ 开头的话题，Excel 会当公式算，前面加个单引号
            sheet.writerows({**row, "topic": "'" + row["topic"] if re.match(r"\s*[=+\-@＝＋－＠]", row["topic"]) else row["topic"]} for row in rows)
        print(f"{len(rows)} 条，存到 {options.csv}")
        return 0 if rows else 1
    if not rows:
        print("没有找到。存档每天早上加上前一天的，每 4 小时读一次榜，两次之间上过又下的可能没记到。", file=sys.stderr)
        return 1
    shown = None
    for row in rows:
        head = (row["platform"], None if options.search else row["date"])
        if head != shown:
            print(f"\n{BOARDS[row['platform']]}{'' if options.search else '，' + row['date']}")
            shown = head
        seen = row["first_seen"] if row["first_seen"] == row["last_seen"] else f"{row['first_seen']}–{row['last_seen']}"
        print(f"{row['date'] + '  ' if options.search else ''}最高第 {row['best_rank']:>2}  {row['topic']}  热度 {row['peak_heat'] or '-'}  {seen}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
