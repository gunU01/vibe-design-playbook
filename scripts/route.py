#!/usr/bin/env python3
"""Choose one local playbook prompt. Does not fetch references or change files."""
import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
TOPICS = {
    "01": ("brief", "목표", "요구사항"),
    "02": ("audit", "진단", "왜 불편", "왜 이상"),
    "03": ("reference", "레퍼런스", "참고", "벤치마크"),
    "04": ("art direction", "visual direction", "디자인 방향"),
    "05": ("design token", "디자인 토큰", "테마 토큰"),
    "06": ("typography", "글꼴", "타이포", "폰트"),
    "07": ("spacing", "layout", "간격", "레이아웃", "정렬"),
    "08": ("color", "shadow", "색상", "그림자"),
    "09": ("hero", "첫 화면"),
    "10": ("cta", "전환 버튼", "주요 버튼"),
    "11": ("pricing", "가격표", "요금제"),
    "12": ("form", "양식", "가입 폼", "입력 검증"),
    "13": ("footer", "푸터", "하단 메뉴"),
    "14": ("navigation", "내비게이션", "사이드바"),
    "15": ("responsive", "mobile", "모바일", "반응형", "줄바꿈"),
    "16": ("empty state", "loading", "스켈레톤", "빈 상태", "로딩", "에러 상태", "스트리밍 상태"),
    "17": ("ux copy", "문구", "문장"),
    "18": ("imagery", "일러스트", "이미지", "아이콘"),
    "19": ("micro-interaction", "interaction", "전환", "인터랙션", "모션", "애니메이션"),
    "20": ("scroll", "3d", "스크롤", "시네마틱"),
    "21": ("accessibility", "wcag", "screen reader", "keyboard", "접근성", "스크린리더", "키보드", "포커스"),
    "22": ("performance", "lighthouse", "성능", "느려", "버벅"),
    "23": ("before and after", "전후", "회귀", "결과 검증"),
    "24": ("final polish", "마무리", "출시 전"),
    "25": ("motionsites",),
    "26": ("motionsites studio",),
    "27": ("cta gallery",),
    "28": ("fontshare",),
    "29": ("footer design",),
    "30": ("60fps",),
    "31": ("live tuning", "live sliders", "control panel", "프리셋", "실시간 조정", "컨트롤 패널", "슬라이더"),
}


def matches(term, query):
    if term.isascii():
        return bool(re.search(r"(?<![\w])" + re.escape(term) + r"(?![\w])", query))
    return term in query


def choose(catalog, query):
    query = " ".join(query.casefold().split())
    scores = {}
    for ident, terms in TOPICS.items():
        hits = [len(term) for term in terms if matches(term, query)]
        if hits:
            scores[ident] = (max(hits), sum(hits))
    best = max(scores.values(), default=None)
    ranked = sorted(ident for ident, score in scores.items() if score == best)
    by_id = {item["id"]: item for item in catalog}
    if len(ranked) == 1:
        return by_id[ranked[0]], []
    # Do not guess when two equal-strength cues point to different edits.
    return by_id["02"], ranked


def route(item, requested_mode, alternatives):
    return {
        "id": item["id"],
        "title": item["title"],
        "path": item["path"],
        "prompt_mode": item["mode"],
        "mode": "change" if requested_mode == item["mode"] == "change" and not alternatives else "analyze",
        "inputs": item["inputs"],
        "alternatives": alternatives,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    selector = parser.add_mutually_exclusive_group(required=True)
    selector.add_argument("--id", choices=sorted(TOPICS))
    selector.add_argument("--query", help="literal user request, preferably a short feature phrase")
    parser.add_argument("--mode", choices=("analyze", "change"), default="analyze")
    args = parser.parse_args()
    catalog = json.loads((ROOT / "prompts/catalog.json").read_text(encoding="utf-8"))
    if args.id:
        item, alternatives = next(p for p in catalog if p["id"] == args.id), []
    else:
        item, alternatives = choose(catalog, args.query[:1000])
    print(json.dumps(route(item,args.mode,alternatives),ensure_ascii=False,separators=(",",":")))


if __name__ == "__main__":
    main()
