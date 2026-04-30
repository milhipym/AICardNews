# 인스타 카드뉴스 자동 생성 시스템 - 기획서

> Claude Code 작업용 마스터 문서. 이 파일을 기준으로 Phase 1부터 단계적으로 구축한다.

---

## 1. 시스템 목적

인스타그램 카드뉴스 운영의 **생성 단계를 자동화**하고, 게시 후 **성과를 학습**하여 다음 콘텐츠 품질을 점진적으로 끌어올리는 폐루프 시스템.

- **자동화 범위**: 주제 발굴 → 카피 생성 → 이미지 생성 → 성과 분석 → 다음 주제 추천
- **수동 범위**: 인스타그램 업로드 (의도적으로 수동 유지 — 품질 게이트 역할)
- **사용 환경**: 개인 서버 또는 미니PC (외부 통신 가능, 폐쇄망 아님)

---

## 2. 카드뉴스 5장 구조 (고정 템플릿)

| # | 슬라이드 | 역할 | 독자 반응 목표 |
|---|---|---|---|
| 1 | HOOK | 썸네일, 스크롤 멈춤 | "내 얘기잖아?" → 클릭 |
| 2 | PROBLEM | 문제 제기, 공감 | "맞아, 계속 봐야겠어" → 다음 장 |
| 3 | LIST | 번호 리스트 | "저장!" → 저장수 ↑ |
| 4 | STAT | 놀라운 통계 | "공유!" → 공유수 ↑ |
| 5 | CTA | 행동 유도 | "팔로우!" → 팔로워 ↑ |

각 슬라이드는 **독립된 Pillow 템플릿 함수**로 구현하여 텍스트만 갈아끼우면 무한 생산 가능하도록 설계.

---

## 3. 전체 아키텍처

```
┌─────────────────────────────────────────────────────────┐
│                    Web UI (Streamlit)                    │
│           주제 입력 / 생성 확인 / 대시보드                  │
└─────────────────────────────────────────────────────────┘
                           │
┌──────────────────────────┴──────────────────────────────┐
│                  FastAPI Backend                         │
└──────────────────────────────────────────────────────────┘
        │              │              │              │
        ▼              ▼              ▼              ▼
   [기획 모듈]    [생성 모듈]    [분석 모듈]    [추천 모듈]
   - Trend       - LLM(OpenAI) - Instagram   - 성과 학습
   - Topic       - Pillow      - Graph API   - 주제 큐
                                              (읽기 전용)
        ↓              ↓              ↓              ↓
┌──────────────────────────────────────────────────────────┐
│        SQLite (시작) → PostgreSQL (확장 시)               │
│   게시물·성과·템플릿·트렌드 키워드 적재                     │
└──────────────────────────────────────────────────────────┘
```

---

## 4. 기술 스택

| 영역 | 도구 | 비고 |
|---|---|---|
| 백엔드 | FastAPI | OpenAI 스트리밍 자연스러움 |
| 프론트 | Streamlit | 빠른 프로토타입, 대시보드 내장 |
| DB | SQLite (시작) | 단일 사용자면 충분 |
| 이미지 | Pillow + numpy | 텍스처 효과용 |
| LLM | OpenAI GPT-4o-mini | 한국어 가성비 |
| 스케줄러 | APScheduler | 24h 후 자동 분석 수집 |
| 트렌드 | pytrends, Naver DataLab | 무료 |
| 인스타 분석 | Instagram Graph API | 비즈니스 계정 필수 (분석만, 업로드 X) |

---

## 5. 디렉토리 구조

```
cardnews-system/
├── api/
│   ├── main.py
│   └── routes/
│       ├── generate.py
│       ├── analytics.py
│       └── topics.py
├── core/
│   ├── llm.py                  # OpenAI 래퍼
│   ├── designer/
│   │   ├── themes.py           # 디자인 토큰
│   │   ├── effects.py          # 노이즈, 그라디언트, 그레인
│   │   └── templates/
│   │       ├── hook.py
│   │       ├── problem.py
│   │       ├── list_slide.py
│   │       ├── stat.py
│   │       └── cta.py
│   ├── trends.py               # pytrends, naver datalab
│   └── instagram.py            # Graph API (분석만)
├── jobs/
│   └── analytics_collector.py  # 24h 후 성과 수집
├── db/
│   ├── models.py
│   └── schema.sql
├── ui/
│   └── dashboard.py            # Streamlit
├── assets/
│   └── fonts/                  # 사용자가 직접 ttf 배치
├── output/                     # 생성된 PNG
├── examples/
│   └── preview.py              # 템플릿 미리보기
├── docs/
│   └── PLAN.md                 # 이 파일
├── .env.example
├── requirements.txt
└── README.md
```

---

## 6. 디자인 시스템

### 6.1 디자인 토큰 (themes.py)

```python
THEMES = {
    "noir":      {"bg": "#0a0a0a", "accent": "#ffd60a", "text": "#ffffff"},
    "pastel":    {"bg": "#fef3e8", "accent": "#ff6b6b", "text": "#2d2d2d"},
    "y2k":       {"bg": "#c4f0ff", "accent": "#ff00aa", "text": "#000000"},
    "newspaper": {"bg": "#f4f1ea", "accent": "#000000", "text": "#1a1a1a"},
}
```

LLM이 주제 톤을 분석해 테마 자동 선택. 사용자가 UI에서 오버라이드 가능.

### 6.2 트렌디 효과 (effects.py)

- 노이즈/그레인 텍스처 오버레이
- 형광색 하이라이트 박스 (특정 단어 강조)
- 비대칭 레이아웃 (그리드 깨기)
- 큰 숫자 + 작은 캡션 대비
- 손글씨 폰트 한 단어 섞기
- 스티커형 뱃지 (회전 + 그림자)

### 6.3 폰트

- **본문**: Pretendard
- **포인트**: Gmarket Sans, 산돌고딕Neo
- **손글씨**: Cafe24 Ssurround 등
- 사용자가 `assets/fonts/`에 ttf 직접 배치
- 폰트 미존재 시 시스템 기본 폰트로 fallback

### 6.4 사이즈 규격

- **1080 × 1440 px** (인스타 캐러셀 4:5 비율, 권장 최고 해상도)
- 모든 템플릿 동일 캔버스

---

## 7. 데이터 모델

```sql
CREATE TABLE posts (
    id INTEGER PRIMARY KEY,
    topic TEXT,
    hook TEXT,
    theme TEXT,
    template_combo TEXT,
    caption TEXT,
    hashtags TEXT,
    first_comment TEXT,
    created_at TIMESTAMP,
    posted_at TIMESTAMP,
    instagram_post_id TEXT
);

CREATE TABLE metrics (
    id INTEGER PRIMARY KEY,
    post_id INTEGER REFERENCES posts(id),
    collected_at TIMESTAMP,
    reach INT,
    impressions INT,
    saves INT,
    shares INT,
    follows_from_post INT,
    profile_visits INT,
    save_rate REAL,
    share_rate REAL
);

CREATE TABLE topic_queue (
    id INTEGER PRIMARY KEY,
    topic TEXT,
    source TEXT,
    score REAL,
    status TEXT,
    created_at TIMESTAMP
);
```

---

## 8. 핵심 모듈 명세

### 8.1 주제 발굴 (Topic Discovery)

| 소스 | 용도 |
|---|---|
| Google Trends API (pytrends) | 한국 급상승 키워드 |
| Naver DataLab | 한국 검색어 트렌드 |
| 자사 과거 성과 DB | 어떤 주제가 잘 됐는지 |

→ LLM이 트렌드 키워드 + 과거 고성과 패턴을 받아 **주제 후보 10개 생성**, 사용자가 1개 선택.

### 8.2 생성 (Content Generation)

```
OpenAI GPT-4o-mini
  ├─ 1차: 슬라이드 5장 기획 JSON
  ├─ 2차: 카피 다듬기 (훅 강도 ↑)
  └─ 3차: 해시태그 30개 + 캡션 + 첫 댓글 생성
        ↓
Pillow 템플릿 함수
        ↓
PNG 5장 + 캡션/해시태그 텍스트
```

### 8.3 분석 수집 (Analytics Collector)

- 사용자가 인스타 업로드 후 UI에서 `instagram_post_id` 입력
- APScheduler가 24h, 7d 시점에 Graph API 호출
- metrics 테이블에 적재

### 8.4 학습/추천 (Recommendation)

```
DB 누적 데이터 → 주간 분석:
  - 어떤 훅 패턴이 도달률 ↑?
  - 어떤 테마가 저장률 ↑?
  - 어떤 시간대가 좋은가?
        ↓
다음 주제 추천 시 LLM 컨텍스트로 주입
```

---

## 9. 사용자 워크플로우

```
1. Streamlit 대시보드 접속
2. "오늘 추천 주제" 카드 5장 중 1개 선택 (또는 직접 입력)
3. 테마 선택 (LLM 추천 + 수동 오버라이드)
4. [생성 시작] 버튼
5. 30초~1분 대기 → PNG 5장 + 캡션/해시태그/첫 댓글 미리보기
6. 마음에 들면 [다운로드] → ZIP으로 5장 + 텍스트 파일
7. 스마트폰으로 옮겨 인스타 앱으로 수동 업로드
8. 업로드 후 대시보드에서 [업로드 완료] 클릭 → instagram_post_id 입력
9. 24h 후 자동으로 성과 데이터 수집 → 대시보드에 반영
10. 다음 주제 추천 시 학습 데이터로 활용
```

---

## 10. 단계별 구축 로드맵

### Phase 1 — MVP (이번 세션)
- 디렉토리 구조 + requirements.txt + .env.example
- Pillow 템플릿 5종 (hook/problem/list/stat/cta)
- 더미 데이터로 examples/preview.py 실행 → 5장 PNG 확인
- 시스템 폰트 fallback 처리

### Phase 2 — LLM 연동
### Phase 3 — UI + DB
### Phase 4 — 디자인 확장
### Phase 5 — 트렌드 발굴
### Phase 6 — 분석 루프 (선택)

---

## 11. Phase 1 작업 지시 (Claude Code용)

다음 항목만 수행:

1. 위 디렉토리 구조 그대로 폴더/빈 파일 생성
2. `requirements.txt` 작성 (Pillow, numpy 정도만)
3. `.env.example` 작성 (OPENAI_API_KEY, INSTAGRAM_ACCESS_TOKEN 등 키만 명시)
4. `core/designer/templates/` 안에 슬라이드 5종 함수 구현
5. `core/designer/themes.py`에 THEMES dict 정의
6. `examples/preview.py`에 더미 데이터로 5장 호출하는 스크립트
7. preview.py 실행해서 `output/` 폴더에 5장 잘 떨어지는지 검증
8. README.md에 실행 방법 1~2줄 추가

---

## 12. 비용 시뮬레이션 (월 30개 게시 기준)

| 항목 | 비용 |
|---|---|
| OpenAI GPT-4o-mini | $3~5 |
| Instagram Graph API | 무료 |
| 트렌드 API | 무료 |
| 서버 (개인 미니PC) | 전기료만 |
| **합계** | **월 1만원 이하** |

---

## 13. 주의사항

1. **인스타 업로드는 수동**
2. **Graph API 분석은 비즈니스/크리에이터 계정 + Facebook 페이지 연결 필수**
3. **STAT 슬라이드 통계는 반드시 출처 검증**
4. **Graph API 메트릭은 24시간 후 안정화**
5. **폰트 라이선스 확인 후 ttf 배치**
6. **API 키는 .env 파일로만 관리**
