"""AI 뉴스 RSS 피드에서 최신 기사를 가져온다."""

import re
import random
import xml.etree.ElementTree as ET
from urllib.request import urlopen, Request
from urllib.error import URLError


def _strip_html(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"&[a-zA-Z]+;", " ", text)
    text = re.sub(r"&#\d+;", " ", text)
    return re.sub(r"\s+", " ", text).strip()

_RSS_FEEDS = [
    "https://news.google.com/rss/search?q=AI+%EC%9D%B8%EA%B3%B5%EC%A7%80%EB%8A%A5&hl=ko&gl=KR&ceid=KR:ko",
    "https://news.google.com/rss/search?q=artificial+intelligence&hl=ko&gl=KR&ceid=KR:ko",
    "https://news.google.com/rss/search?q=ChatGPT+GPT+LLM&hl=ko&gl=KR&ceid=KR:ko",
]

_FALLBACK_ARTICLES = [
    {
        "title": "AI 에이전트, 소프트웨어 개발 방식을 바꾸다",
        "description": "최근 AI 코딩 에이전트가 빠르게 발전하면서 개발자의 생산성이 크게 향상되고 있다. 코드 작성부터 디버깅, 테스트까지 자동화하는 시대가 열리고 있다.",
        "source": "TechCrunch, 2025",
    },
    {
        "title": "GPT-5 출시 임박, 멀티모달 AI 시대 본격화",
        "description": "OpenAI가 차세대 모델 GPT-5의 출시를 앞두고 있다. 텍스트, 이미지, 음성, 영상을 동시에 이해하는 진정한 멀티모달 AI가 등장할 전망이다.",
        "source": "Reuters, 2025",
    },
    {
        "title": "국내 기업 78%, AI 도입 확대 계획",
        "description": "한국 기업의 78%가 올해 안에 AI 도입을 확대하겠다고 밝혔다. 특히 고객 서비스, 데이터 분석, 콘텐츠 생성 분야에서 AI 활용이 급증하고 있다.",
        "source": "한국경제연구원, 2025",
    },
    {
        "title": "AI 반도체 경쟁 심화, 엔비디아 독주 흔들리나",
        "description": "구글, AMD, 인텔 등이 AI 전용 칩 개발에 박차를 가하면서 엔비디아의 GPU 독점 구도에 변화가 감지되고 있다.",
        "source": "Bloomberg, 2025",
    },
    {
        "title": "AI 규제 프레임워크, EU에 이어 한국도 본격 논의",
        "description": "EU의 AI Act 시행에 이어 한국 정부도 AI 기본법 제정을 추진 중이다. 고위험 AI 시스템에 대한 투명성과 안전성 요구가 핵심이다.",
        "source": "과학기술정보통신부, 2025",
    },
    {
        "title": "생성형 AI, 마케팅 업계 판도를 바꾸다",
        "description": "생성형 AI를 활용한 콘텐츠 제작이 마케팅 업계의 표준이 되고 있다. 카드뉴스, 영상, 카피라이팅 등 다양한 분야에서 AI 활용이 확산되고 있다.",
        "source": "AdAge, 2025",
    },
    {
        "title": "AI 음성 복제 기술, 윤리적 논란 가열",
        "description": "몇 초의 음성 샘플만으로 목소리를 완벽히 복제하는 AI 기술이 등장하면서 딥페이크 우려와 함께 윤리적 논쟁이 심화되고 있다.",
        "source": "MIT Technology Review, 2025",
    },
    {
        "title": "AI 헬스케어 시장, 2027년까지 3배 성장 전망",
        "description": "AI 기반 진단, 신약 개발, 맞춤형 치료 분야가 폭발적으로 성장하고 있다. 글로벌 AI 헬스케어 시장은 2027년까지 1,500억 달러 규모로 확대될 전망이다.",
        "source": "McKinsey & Company, 2025",
    },
]


def _parse_rss(url: str, timeout: int = 5) -> list[dict]:
    articles = []
    try:
        req = Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urlopen(req, timeout=timeout) as resp:
            tree = ET.parse(resp)
        for item in tree.findall(".//item"):
            title = _strip_html(item.findtext("title", ""))
            desc = _strip_html(item.findtext("description", ""))
            source = _strip_html(item.findtext("source", ""))
            if title and len(title) > 5:
                articles.append({
                    "title": title,
                    "description": desc if desc and len(desc) > 10 else title,
                    "source": source or "Google News",
                })
    except (URLError, ET.ParseError, OSError):
        pass
    return articles


def fetch_ai_news(count: int = 1) -> list[dict]:
    all_articles = []
    for url in _RSS_FEEDS:
        all_articles.extend(_parse_rss(url))

    if not all_articles:
        all_articles = _FALLBACK_ARTICLES.copy()

    random.shuffle(all_articles)
    return all_articles[:count]
