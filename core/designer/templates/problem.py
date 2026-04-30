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
    muted = theme["muted"]

    img = Image.new("RGB", (WIDTH, HEIGHT), bg)
    draw = ImageDraw.Draw(img)

    # 상단 장식 바
    draw.rectangle([0, 0, WIDTH, 8], fill=accent)

    # 제목
    title_font = load_font(50, bold=True)
    title = data.get("title", "문제 제기")
    title_lines = wrap_text(draw, title, title_font, WIDTH - 200)
    y = 200
    for line in title_lines:
        bbox = draw.textbbox((0, 0), line, font=title_font)
        draw.text((100, y), line, font=title_font, fill=accent)
        y += bbox[3] - bbox[1] + 12

    # 제목 밑 장식선
    y += 24
    draw.rectangle([100, y, 220, y + 4], fill=accent)
    y += 50

    # 본문 카드
    body_font = load_font(36)
    body = data.get("body", "본문 텍스트")
    body_lines = wrap_text(draw, body, body_font, WIDTH - 280)
    card_text_h = len(body_lines) * 58 + 80
    draw.rounded_rectangle(
        [80, y, WIDTH - 80, y + card_text_h],
        radius=20, fill=card_bg,
    )

    ty = y + 40
    for line in body_lines:
        draw.text((120, ty), line, font=body_font, fill=text_color)
        ty += 58

    y += card_text_h + 40

    # 출처 인용 바
    quote = data.get("quote", "")
    if quote:
        quote_font = load_font(30)
        quote_lines = wrap_text(draw, quote, quote_font, WIDTH - 280)
        bar_h = len(quote_lines) * 46 + 20
        draw.rectangle([80, y, 88, y + bar_h], fill=accent)
        qy = y + 10
        for line in quote_lines:
            draw.text((110, qy), line, font=quote_font, fill=muted)
            qy += 46

    # 하단 영역
    draw.rectangle([0, HEIGHT - 120, WIDTH, HEIGHT], fill=accent)
    page_font = load_font(28, bold=True)
    draw.text((WIDTH // 2 - 20, HEIGHT - 80), "2 / 5", font=page_font, fill=bg)

    return img
