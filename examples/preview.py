"""더미 데이터로 카드뉴스 5장을 생성하여 output/ 폴더에 저장한다."""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from core.designer.templates import hook, problem, list_slide, stat, cta

THEME = "noir"

DUMMY_DATA = [
    {
        "module": hook,
        "filename": "slide_1_hook.png",
        "data": {
            "theme": THEME,
            "category": "자기계발",
            "hook": "왜 매일 아침이\n괴로울까?",
            "subtitle": "당신만 그런 게 아닙니다",
        },
    },
    {
        "module": problem,
        "filename": "slide_2_problem.png",
        "data": {
            "theme": THEME,
            "title": "현대인의 수면 부채",
            "body": "한국 성인 평균 수면 시간은 6시간 48분.\n"
                    "OECD 최하위권입니다.\n"
                    "수면 부족은 집중력, 면역력, 정서 안정\n"
                    "모두에 악영향을 줍니다.",
            "quote": "\"잠이 보약이다\" — 옛 속담",
        },
    },
    {
        "module": list_slide,
        "filename": "slide_3_list.png",
        "data": {
            "theme": THEME,
            "title": "숙면을 위한 3가지 습관",
            "items": [
                "취침 1시간 전 스마트폰 끄기",
                "매일 같은 시간에 기상하기",
                "카페인은 오후 2시 전까지만",
            ],
        },
    },
    {
        "module": stat,
        "filename": "slide_4_stat.png",
        "data": {
            "theme": THEME,
            "label": "알고 계셨나요?",
            "stat": "73%",
            "caption": "수면 습관을 개선한 사람 중\n73%가 업무 생산성 향상을 경험했습니다.",
            "source": "National Sleep Foundation, 2023",
        },
    },
    {
        "module": cta,
        "filename": "slide_5_cta.png",
        "data": {
            "theme": THEME,
            "thanks": "여기까지 읽어주셔서 감사합니다",
            "cta": "팔로우하기",
            "sub": "저장 & 공유도 큰 힘이 됩니다!",
            "handle": "@sleep_better_kr",
        },
    },
]

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    for entry in DUMMY_DATA:
        module = entry["module"]
        img = module.render(entry["data"])
        path = os.path.join(OUTPUT_DIR, entry["filename"])
        img.save(path)
        print(f"[OK] {entry['filename']}  ({img.size[0]}x{img.size[1]})")

    print(f"\n총 {len(DUMMY_DATA)}장 생성 완료 → {os.path.abspath(OUTPUT_DIR)}")


if __name__ == "__main__":
    main()
