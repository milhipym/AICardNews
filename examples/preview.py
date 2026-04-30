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
    {"stat": "3.4조$", "caption": "AI 산업이 창출할\n글로벌 경제 가치는 3.4조 달러입니다.", "source": "PwC, 2025"},
]

_LIST_ITEMS_POOL = [
    [
        {"title": "기술 생태계 재편", "desc": "기존 산업 구조가 빠르게 변화하고 있습니다"},
        {"title": "일자리 지형 변화", "desc": "새로운 직종 등장, 기존 업무 자동화 가속"},
        {"title": "투자 기회 포착", "desc": "관련 기업과 기술에 대한 관심이 급증 중"},
    ],
    [
        {"title": "비용 절감 효과", "desc": "업무 자동화로 운영비 30~50% 절감 가능"},
        {"title": "생산성 혁신", "desc": "반복 작업에서 해방, 창의적 업무에 집중"},
        {"title": "경쟁력 차이", "desc": "AI 도입 기업 vs 미도입 기업 격차 확대"},
    ],
    [
        {"title": "글로벌 규제 동향", "desc": "각국 정부의 AI 법안이 시장에 직접 영향"},
        {"title": "데이터 보안 이슈", "desc": "AI 활용 확대에 따른 개인정보 보호 중요성"},
        {"title": "윤리적 과제", "desc": "편향성, 투명성, 책임 소재에 대한 논의 필수"},
    ],
    [
        {"title": "소비자 행동 변화", "desc": "AI 추천 시스템이 구매 결정을 좌우"},
        {"title": "콘텐츠 혁명", "desc": "생성형 AI로 콘텐츠 제작 비용 90% 감소"},
        {"title": "맞춤화 시대", "desc": "개인별 최적화된 서비스가 표준이 되는 중"},
    ],
    [
        {"title": "스타트업 기회", "desc": "AI 기반 창업이 역대 최고 수준으로 증가"},
        {"title": "대기업 전략 전환", "desc": "모든 산업에서 AI-First 전략을 채택 중"},
        {"title": "인재 시장 과열", "desc": "AI 전문 인력 수요가 공급의 3배를 초과"},
    ],
]


def _build_slides(article: dict, theme: str) -> list[dict]:
    title = article["title"]
    desc = article["description"]
    source = article.get("source", "뉴스")

    hook_text = random.choice(_HOOK_PATTERNS)(title)
    stat_data = random.choice(_STAT_POOL)
    list_items = random.choice(_LIST_ITEMS_POOL)

    words = title.split()
    short_title = " ".join(words[:7]) + ("..." if len(words) > 7 else "")

    return [
        {
            "module": hook,
            "slide": "hook",
            "data": {
                "theme": theme,
                "category": "AI NEWS",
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
                "body": desc[:150] if len(desc) > 150 else desc,
                "quote": f"— {source}",
            },
        },
        {
            "module": list_slide,
            "slide": "list",
            "data": {
                "theme": theme,
                "title": "왜 주목해야 할까?",
                "items": list_items,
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

    print("[뉴스 검색 중...]")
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
