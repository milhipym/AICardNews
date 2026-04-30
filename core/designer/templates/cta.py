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

    # 큰 장식 원 (배경 요소)
    draw.ellipse(
        [WIDTH // 2 - 200, 260, WIDTH // 2 + 200, 660],
        outline=accent, width=3,
    )
    draw.ellipse(
        [WIDTH // 2 - 240, 220, WIDTH // 2 + 240, 700],
        outline=accent, width=1,
    )

    # 감사 메시지
    thanks_font = load_font(42, bold=True)
    thanks = data.get("thanks", "여기까지 읽어주셔서 감사합니다")
    lines = wrap_text(draw, thanks, thanks_font, WIDTH - 200)
    y = 360
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=thanks_font)
        lw = bbox[2] - bbox[0]
        draw.text(((WIDTH - lw) // 2, y), line, font=thanks_font, fill=text_color)
        y += bbox[3] - bbox[1] + 16

    y += 80

    # CTA 버튼
    cta_font = load_font(44, bold=True)
    cta_text = data.get("cta", "팔로우하기")
    bbox = draw.textbbox((0, 0), cta_text, font=cta_font)
    btn_w = bbox[2] - bbox[0] + 100
    btn_h = bbox[3] - bbox[1] + 50
    btn_x = (WIDTH - btn_w) // 2
    btn_y = y
    draw.rounded_rectangle(
        [btn_x, btn_y, btn_x + btn_w, btn_y + btn_h],
        radius=btn_h // 2, fill=accent,
    )
    draw.text((btn_x + 50, btn_y + 25), cta_text, font=cta_font, fill=bg)

    # 부가 안내
    sub_font = load_font(28)
    sub = data.get("sub", "저장 & 공유도 큰 힘이 됩니다!")
    y = btn_y + btn_h + 50
    bbox = draw.textbbox((0, 0), sub, font=sub_font)
    sw = bbox[2] - bbox[0]
    draw.text(((WIDTH - sw) // 2, y), sub, font=sub_font, fill=muted)

    # 계정명
    handle_font = load_font(36, bold=True)
    handle = data.get("handle", "@your_account")
    y += 70
    bbox = draw.textbbox((0, 0), handle, font=handle_font)
    hw = bbox[2] - bbox[0]
    draw.text(((WIDTH - hw) // 2, y), handle, font=handle_font, fill=accent)

    # 하단 영역
    draw.rectangle([0, HEIGHT - 120, WIDTH, HEIGHT], fill=accent)
    page_font = load_font(28, bold=True)
    draw.text((WIDTH // 2 - 20, HEIGHT - 80), "5 / 5", font=page_font, fill=bg)

    return img
