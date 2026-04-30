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

    # 상단 레이블
    label_font = load_font(32)
    label = data.get("label", "놀라운 사실")
    bbox = draw.textbbox((0, 0), label, font=label_font)
    lw = bbox[2] - bbox[0]
    draw.text(((WIDTH - lw) // 2, 350), label, font=label_font, fill=text_color)

    # 큰 숫자/통계
    stat_font = load_font(120, bold=True)
    stat_text = data.get("stat", "73%")
    bbox = draw.textbbox((0, 0), stat_text, font=stat_font)
    sw = bbox[2] - bbox[0]
    draw.text(((WIDTH - sw) // 2, 480), stat_text, font=stat_font, fill=accent)

    # 설명 캡션
    caption_font = load_font(36)
    caption = data.get("caption", "통계 설명")
    cap_lines = wrap_text(draw, caption, caption_font, WIDTH - 200)
    y = 680
    for line in cap_lines:
        bbox = draw.textbbox((0, 0), line, font=caption_font)
        lw = bbox[2] - bbox[0]
        draw.text(((WIDTH - lw) // 2, y), line, font=caption_font, fill=text_color)
        y += bbox[3] - bbox[1] + 16

    # 출처
    source_font = load_font(24)
    source = data.get("source", "")
    if source:
        y += 40
        source_text = f"출처: {source}"
        bbox = draw.textbbox((0, 0), source_text, font=source_font)
        sw = bbox[2] - bbox[0]
        draw.text(((WIDTH - sw) // 2, y), source_text, font=source_font, fill=text_color)

    # 페이지 표시
    page_font = load_font(28)
    draw.text((WIDTH // 2 - 20, HEIGHT - 150), "4 / 5", font=page_font, fill=text_color)

    return img
