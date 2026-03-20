#!/usr/bin/env python3
from __future__ import annotations

def calc(news_relevance:int, concept_purity:int, fundamentals:int, trading_quality:int, continuity:int, risk_penalty:int) -> int:
    total = news_relevance + concept_purity + fundamentals + trading_quality + continuity + risk_penalty
    return max(0, min(100, total))

if __name__ == "__main__":
    examples = [
        (22, 18, 12, 12, 11, -5),
        (18, 15, 10, 11, 8, -8),
    ]
    for idx, args in enumerate(examples, 1):
        print(f"样例{idx}: 分数={calc(*args)} 参数={args}")
