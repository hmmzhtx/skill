#!/usr/bin/env python3
from __future__ import annotations
import re
from urllib.request import Request, urlopen

URL = "https://data.cfi.cn/data_ndkA0A1934A1935A5013.html#A0A1934A1935"

def main() -> int:
    try:
        req = Request(URL, headers={"User-Agent": "Mozilla/5.0"})
        html = urlopen(req, timeout=15).read().decode("utf-8", errors="ignore")
    except Exception as exc:
        print(f"抓取失败：{exc}")
        return 1

    title = re.search(r"<title>(.*?)</title>", html, re.I | re.S)
    print("页面标题：", title.group(1).strip() if title else "未找到")
    concepts = sorted(set(re.findall(r">([^<>]{2,20}概念|[^<>]{2,20}板块)<", html)))
    print(f"提取到概念候选数量：{len(concepts)}")
    for item in concepts[:100]:
        print(item)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
