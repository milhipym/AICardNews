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
    title_font = load_font(56, bold=True)
    title = data.get("title", "문제 제기")
    title_lines = wrap_text(draw, title, title_font, WIDTH - 160)
    y = 280
    for line in title_lines:
        bbox = draw.textbbox((0, 0), line, font=title_font)
        lw = bbox[2] - bbox[0]
        draw.text(((WIDTH - lw) // 2, y), line, font=title_font, fill=accent)
        y += bbox[3] - bbox[1] + 16

    # 구분선
    y += 30
    draw.line([(WIDTH // 2 - 60, y), (WIDTH // 2 + 60, y)], fill=accent, width=3)
    y += 60

    # 본문
    body_font = load_font(38)
    body = data.get("body", "본문 텍스트")
    body_lines = wrap_text(draw, body, body_font, WIDTH - 200)
    for line in body_lines:
        bbox = draw.textbbox((0, 0), line, font=body_font)
        lw = bbox[2] - bbox[0]
        draw.text(((WIDTH - lw) // 2, y), line, font=body_font, fill=text_color)
        y += bbox[3] - bbox[1] + 20

    # 강조 인용
    quote = data.get("quote", "")
    if quote:
        y += 50
        quote_font = load_font(34)
        draw.rectangle(
            [80, y - 10, 86, y + 60], fill=accent,
        )
        draw.text((110, y), quote, font=quote_font, fill=text_color)

    # 페이지 표시
    page_font = load_font(28)
    draw.text((WIDTH // 2 - 20, HEIGHT - 150), "2 / 5", font=page_font, fill=text_color)

    return img
