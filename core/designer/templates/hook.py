from PIL import Image, ImageDraw
from core.designer.font_utils import load_font, wrap_text
from core.designer.themes import THEMES, DEFAULT_THEME

WIDTH, HEIGHT = 1080, 1440


def render(data: dict) -> Image.Image:
    theme = THEMES.get(data.get("theme", DEFAULT_THEME), THEMES[DEFAULT_THEME])
    bg = theme["bg"]
    accent = theme["accent"]
    text_color = theme["text"]
    muted = theme["muted"]

    img = Image.new("RGB", (WIDTH, HEIGHT), bg)
    draw = ImageDraw.Draw(img)

    # 상단 장식 바
    draw.rectangle([0, 0, WIDTH, 8], fill=accent)

    # 좌측 세로 장식선
    draw.rectangle([60, 200, 66, HEIGHT - 200], fill=accent)

    # 카테고리 뱃지
    badge_font = load_font(28, bold=True)
    category = data.get("category", "TOPIC")
    badge_bbox = draw.textbbox((0, 0), category, font=badge_font)
    bw = badge_bbox[2] - badge_bbox[0] + 48
    bh = badge_bbox[3] - badge_bbox[1] + 24
    badge_x = 100
    badge_y = 320
    draw.rounded_rectangle(
        [badge_x, badge_y, badge_x + bw, badge_y + bh],
        radius=bh // 2, fill=accent,
    )
    draw.text(
        (badge_x + 24, badge_y + 12), category,
        font=badge_font, fill=bg,
    )

    # 훅 문장 (대형 텍스트)
    hook_font = load_font(76, bold=True)
    hook_text = data.get("hook", "훅 문장")
    lines = wrap_text(draw, hook_text, hook_font, WIDTH - 200)
    y = 440
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=hook_font)
        draw.text((100, y), line, font=hook_font, fill=text_color)
        y += bbox[3] - bbox[1] + 24

    # 부제
    sub_font = load_font(34)
    subtitle = data.get("subtitle", "")
    if subtitle:
        y += 36
        sub_lines = wrap_text(draw, subtitle, sub_font, WIDTH - 200)
        for line in sub_lines:
            bbox = draw.textbbox((0, 0), line, font=sub_font)
            draw.text((100, y), line, font=sub_font, fill=muted)
            y += bbox[3] - bbox[1] + 12

    # 하단 영역
    draw.rectangle([0, HEIGHT - 120, WIDTH, HEIGHT], fill=accent)
    page_font = load_font(28, bold=True)
    draw.text((WIDTH // 2 - 20, HEIGHT - 80), "1 / 5", font=page_font, fill=bg)

    # 스와이프 안내
    swipe_font = load_font(24)
    draw.text((WIDTH - 240, HEIGHT - 80), "SWIPE →", font=swipe_font, fill=bg)

    return img
