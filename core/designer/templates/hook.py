from PIL import Image, ImageDraw
from core.designer.font_utils import load_font, wrap_text
from core.designer.themes import THEMES, DEFAULT_THEME

WIDTH, HEIGHT = 1080, 1440


def render(data: dict) -> Image.Image:
    theme = THEMES.get(data.get("theme", DEFAULT_THEME), THEMES[DEFAULT_THEME])
    bg = theme["bg"]
    accent = theme["accent"]
    text_color = theme["text"]

    img = Image.new("RGB", (WIDTH, HEIGHT), bg)
    draw = ImageDraw.Draw(img)

    # 카테고리 뱃지
    badge_font = load_font(32, bold=True)
    category = data.get("category", "TOPIC")
    badge_bbox = draw.textbbox((0, 0), category, font=badge_font)
    bw = badge_bbox[2] - badge_bbox[0] + 40
    bh = badge_bbox[3] - badge_bbox[1] + 20
    badge_x = (WIDTH - bw) // 2
    badge_y = 350
    draw.rounded_rectangle(
        [badge_x, badge_y, badge_x + bw, badge_y + bh],
        radius=8, fill=accent,
    )
    draw.text(
        (badge_x + 20, badge_y + 10), category,
        font=badge_font, fill=bg,
    )

    # 훅 문장 (대형 텍스트)
    hook_font = load_font(80, bold=True)
    hook_text = data.get("hook", "훅 문장")
    lines = wrap_text(draw, hook_text, hook_font, WIDTH - 160)
    y = 500
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=hook_font)
        lw = bbox[2] - bbox[0]
        draw.text(((WIDTH - lw) // 2, y), line, font=hook_font, fill=text_color)
        y += bbox[3] - bbox[1] + 20

    # 부제
    sub_font = load_font(36)
    subtitle = data.get("subtitle", "")
    if subtitle:
        sub_lines = wrap_text(draw, subtitle, sub_font, WIDTH - 160)
        y += 40
        for line in sub_lines:
            bbox = draw.textbbox((0, 0), line, font=sub_font)
            lw = bbox[2] - bbox[0]
            draw.text(((WIDTH - lw) // 2, y), line, font=sub_font, fill=text_color)
            y += bbox[3] - bbox[1] + 12

    # 하단 구분선
    draw.line([(100, HEIGHT - 200), (WIDTH - 100, HEIGHT - 200)], fill=accent, width=3)

    # 페이지 표시
    page_font = load_font(28)
    draw.text((WIDTH // 2 - 20, HEIGHT - 150), "1 / 5", font=page_font, fill=text_color)

    return img
