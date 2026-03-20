#!/usr/bin/env python3
from __future__ import annotations
import sys

def build(news: str) -> str:
    return f'''# 单条新闻观察名单

## 新闻原文
{news}

## 1. 新闻可信度
- 需要核验来源、时间、是否为官方确认

## 2. 直接受益概念
- 概念 A：
- 概念 B：

## 3. 间接受益概念
- 概念 C：
- 概念 D：

## 4. 观察名单（5-10只）
| 股票 | 代码 | 所属概念 | 受益级别 | 备注 |
|---|---|---|---|---|

## 5. Top 3 优先观察
### 1）
- 逻辑：
- 风险：

## 6. 可执行结论
- 更适合观察还是交易：
- 哪些票不宜追高：
'''

if __name__ == "__main__":
    news = sys.argv[1] if len(sys.argv) > 1 else "请在命令行传入一条新闻文本。"
    print(build(news))
