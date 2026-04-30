"""AI 최신 뉴스를 검색하여 카드뉴스 5장을 생성한다.

실행할 때마다 새로운 뉴스를 가져오며, 파일명에 날짜시간(시분초)이 포함된다.
"""

import os
import sys
import random
from datetime import datetime

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from core.designer.templates import hook, problem, list_slide, stat, cta
from core.designer.themes import THEMES
from core.news_fetcher import fetch_ai_news

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "output")

_HOOK_PATTERNS = [
    lambda t: f"{t[:12]}...\n알고 계셨나요?" if len(t) > 12 else f"{t}\n이거 실화?",
    lambda t: f"지금 AI 업계에서\n난리 난 이유",
    lambda t: f"모르면 뒤처지는\nAI 최신 소식",
    lambda t: f"이거 안 보면\n후회합니다",
    lambda t: f"AI가 또\n사고 쳤습니다",
]

_STAT_POOL = [
    {"stat": "87%", "caption": "기업 의사결정자 87%가\nAI 도입이 경쟁력에 필수라고 응답했습니다.", "source": "Gartner, 2025"},
    {"stat": "340억$", "caption": "2025년 글로벌 생성형 AI 시장 규모가\n340억 달러에 달할 전망입니다.", "source": "Statista, 2025"},
    {"stat": "2.5배", "caption": "AI 도입 기업의 생산성이\n미도입 기업 대비 2.5배 높습니다.", "source": "McKinsey, 2025"},
    {"stat": "45%", "caption": "개발자의 45%가 이미\nAI 코딩 도구를 업무에 사용 중입니다.", "source": "Stack Overflow, 2025"},
    {"stat": "1,000만", "caption": "전 세계 1,000만 명 이상이\n매일 ChatGPT를 사용하고 있습니다.", "source": "OpenAI, 2025"},
    {"stat": "3.4조", "caption": "AI 산업이 창출할\n글로벌 경제 가치는 3.4조 달러입니다.", "source": "PwC, 2025"},
]


def _build_slides(article: dict, theme: str) -> list[dict]:
    title = article["title"]
    desc = article["description"]
    source = article.get("source", "뉴스")

    hook_text = random.choice(_HOOK_PATTERNS)(title)
    stat_data = random.choice(_STAT_POOL)

    words = title.split()
    short_title = " ".join(words[:6]) + ("..." if len(words) > 6 else "")

    return [
        {
            "module": hook,
            "slide": "hook",
            "data": {
                "theme": theme,
                "category": "AI 뉴스",
                "hook": hook_text,
                "subtitle": short_title,
            },
        },
        {
            "module": problem,
            "slide": "problem",
            "data": {
                "theme": theme,
                "title": short_title,
                "body": desc[:120] if len(desc) > 120 else desc,
                "quote": f"— {source}",
            },
        },
        {
            "module": list_slide,
            "slide": "list",
            "data": {
                "theme": theme,
                "title": "이 뉴스가 중요한 이유",
                "items": [
                    "산업 전반에 미치는 파급력이 큼",
                    "우리 일상과 직결되는 변화",
                    "지금 알아야 기회를 잡을 수 있음",
                ],
            },
        },
        {
            "module": stat,
            "slide": "stat",
            "data": {
                "theme": theme,
                "label": "관련 통계",
                **stat_data,
            },
        },
        {
            "module": cta,
            "slide": "cta",
            "data": {
                "theme": theme,
                "thanks": "AI 소식, 매일 전해드립니다",
                "cta": "팔로우하기",
                "sub": "저장하면 나중에 다시 볼 수 있어요!",
                "handle": "@ai_daily_kr",
            },
        },
    ]


def main():
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    run_dir = os.path.join(OUTPUT_DIR, timestamp)
    os.makedirs(run_dir, exist_ok=True)

    theme = random.choice(list(THEMES.keys()))

    print(f"[뉴스 검색 중...]")
    articles = fetch_ai_news(count=1)
    article = articles[0]

    print(f"[주제] {article['title']}")
    print(f"[테마] {theme}")
    print(f"[출력] {os.path.abspath(run_dir)}\n")

    slides = _build_slides(article, theme)

    for i, entry in enumerate(slides, 1):
        module = entry["module"]
        img = module.render(entry["data"])
        filename = f"slide_{i}_{entry['slide']}_{timestamp}.png"
        path = os.path.join(run_dir, filename)
        img.save(path)
        print(f"  [OK] {filename}  ({img.size[0]}x{img.size[1]})")

    print(f"\n총 {len(slides)}장 생성 완료 → {os.path.abspath(run_dir)}")


if __name__ == "__main__":
    main()
