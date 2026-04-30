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

    # 상단 레이블
    label_font = load_font(30)
    label = data.get("label", "놀라운 사실")
    bbox = draw.textbbox((0, 0), label, font=label_font)
    lw = bbox[2] - bbox[0]
    draw.text(((WIDTH - lw) // 2, 300), label, font=label_font, fill=muted)

    # 큰 숫자 카드
    stat_font = load_font(140, bold=True)
    stat_text = data.get("stat", "73%")
    bbox = draw.textbbox((0, 0), stat_text, font=stat_font)
    sw = bbox[2] - bbox[0]
    sh = bbox[3] - bbox[1]

    card_w = max(sw + 120, 600)
    card_h = sh + 80
    card_x = (WIDTH - card_w) // 2
    card_y = 400
    draw.rounded_rectangle(
        [card_x, card_y, card_x + card_w, card_y + card_h],
        radius=24, fill=card_bg,
    )
    draw.text(
        ((WIDTH - sw) // 2, card_y + 40),
        stat_text, font=stat_font, fill=accent,
    )

    # 장식 밑줄
    line_y = card_y + card_h + 40
    draw.rectangle([(WIDTH // 2 - 40), line_y, (WIDTH // 2 + 40), line_y + 4], fill=accent)

    # 설명 캡션
    caption_font = load_font(34)
    caption = data.get("caption", "통계 설명")
    cap_lines = wrap_text(draw, caption, caption_font, WIDTH - 200)
    y = line_y + 50
    for line in cap_lines:
        bbox = draw.textbbox((0, 0), line, font=caption_font)
        lw = bbox[2] - bbox[0]
        draw.text(((WIDTH - lw) // 2, y), line, font=caption_font, fill=text_color)
        y += bbox[3] - bbox[1] + 18

    # 출처
    source_font = load_font(24)
    source = data.get("source", "")
    if source:
        y += 30
        source_text = f"출처: {source}"
        bbox = draw.textbbox((0, 0), source_text, font=source_font)
        sw = bbox[2] - bbox[0]
        draw.text(((WIDTH - sw) // 2, y), source_text, font=source_font, fill=muted)

    # 하단 영역
    draw.rectangle([0, HEIGHT - 120, WIDTH, HEIGHT], fill=accent)
    page_font = load_font(28, bold=True)
    draw.text((WIDTH // 2 - 20, HEIGHT - 80), "4 / 5", font=page_font, fill=bg)

    return img
