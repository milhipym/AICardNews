from PIL import Image, ImageDraw
from core.designer.font_utils import load_font, wrap_text
from core.designer.themes import THEMES, DEFAULT_THEME

WIDTH, HEIGHT = 1080, 1440


def render(data: dict) -> Image.Image:
    theme = THEMES.get(data.get("theme", DEFAULT_THEME), THEMES[DEFAULT_THEME])
    bg = theme["bg"]
    accent = theme["accent"]
    text_color = theme["text"]
    card_bg = theme["card_bg"]
    card_text = theme["card_text"]

    img = Image.new("RGB", (WIDTH, HEIGHT), bg)
    draw = ImageDraw.Draw(img)

    # 상단 장식 바
    draw.rectangle([0, 0, WIDTH, 8], fill=accent)

    # 제목
    title_font = load_font(48, bold=True)
    title = data.get("title", "핵심 리스트")
    title_lines = wrap_text(draw, title, title_font, WIDTH - 200)
    y = 180
    for line in title_lines:
        bbox = draw.textbbox((0, 0), line, font=title_font)
        draw.text((100, y), line, font=title_font, fill=text_color)
        y += bbox[3] - bbox[1] + 12

    y += 50

    # 리스트 항목 3개
    items = data.get("items", ["항목 1", "항목 2", "항목 3"])
    num_font = load_font(56, bold=True)
    item_title_font = load_font(34, bold=True)
    item_desc_font = load_font(28)

    for i, item in enumerate(items[:3], 1):
        card_y = y

        if isinstance(item, dict):
            item_title = item.get("title", "")
            item_desc = item.get("desc", "")
        else:
            item_title = str(item)
            item_desc = ""

        title_lines_i = wrap_text(draw, item_title, item_title_font, WIDTH - 340)
        desc_lines_i = wrap_text(draw, item_desc, item_desc_font, WIDTH - 340) if item_desc else []
        card_h = max(160, 60 + len(title_lines_i) * 48 + len(desc_lines_i) * 40 + 20)

        # 카드 배경
        draw.rounded_rectangle(
            [80, card_y, WIDTH - 80, card_y + card_h],
            radius=16, fill=card_bg,
        )

        # 번호 원형 뱃지
        circle_x = 120
        circle_y = card_y + 30
        draw.rounded_rectangle(
            [circle_x, circle_y, circle_x + 64, circle_y + 64],
            radius=32, fill=accent,
        )
        num_str = str(i)
        nbbox = draw.textbbox((0, 0), num_str, font=num_font)
        nw = nbbox[2] - nbbox[0]
        nh = nbbox[3] - nbbox[1]
        draw.text(
            (circle_x + (64 - nw) // 2, circle_y + (64 - nh) // 2 - 4),
            num_str, font=num_font, fill=bg,
        )

        # 항목 제목
        ty = card_y + 30
        for line in title_lines_i:
            draw.text((210, ty), line, font=item_title_font, fill=card_text)
            ty += 48

        # 항목 설명
        for line in desc_lines_i:
            draw.text((210, ty), line, font=item_desc_font, fill=theme["muted"])
            ty += 40

        y += card_h + 24

    # 하단 영역
    draw.rectangle([0, HEIGHT - 120, WIDTH, HEIGHT], fill=accent)
    page_font = load_font(28, bold=True)
    draw.text((WIDTH // 2 - 20, HEIGHT - 80), "3 / 5", font=page_font, fill=bg)

    # 저장 안내
    save_font = load_font(24)
    draw.text((WIDTH - 280, HEIGHT - 80), "📌 저장하세요!", font=save_font, fill=bg)

    return img
