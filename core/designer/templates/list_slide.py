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

    # 제목
    title_font = load_font(52, bold=True)
    title = data.get("title", "핵심 리스트")
    title_lines = wrap_text(draw, title, title_font, WIDTH - 160)
    y = 250
    for line in title_lines:
        bbox = draw.textbbox((0, 0), line, font=title_font)
        lw = bbox[2] - bbox[0]
        draw.text(((WIDTH - lw) // 2, y), line, font=title_font, fill=accent)
        y += bbox[3] - bbox[1] + 16

    y += 60

    # 리스트 항목 3개
    items = data.get("items", ["항목 1", "항목 2", "항목 3"])
    num_font = load_font(72, bold=True)
    item_font = load_font(38)

    for i, item in enumerate(items[:3], 1):
        card_y = y
        card_h = 180

        # 카드 배경
        draw.rounded_rectangle(
            [100, card_y, WIDTH - 100, card_y + card_h],
            radius=16, fill=accent + "1A", outline=accent, width=2,
        )

        # 번호
        num_str = str(i)
        draw.text((140, card_y + 30), num_str, font=num_font, fill=accent)

        # 항목 텍스트
        item_lines = wrap_text(draw, item, item_font, WIDTH - 380)
        iy = card_y + 45
        for line in item_lines:
            draw.text((260, iy), line, font=item_font, fill=text_color)
            iy += 50

        y += card_h + 30

    # 페이지 표시
    page_font = load_font(28)
    draw.text((WIDTH // 2 - 20, HEIGHT - 150), "3 / 5", font=page_font, fill=text_color)

    return img
