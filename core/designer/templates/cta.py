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

    # 감사 메시지
    thanks_font = load_font(44)
    thanks = data.get("thanks", "여기까지 읽어주셔서 감사합니다")
    lines = wrap_text(draw, thanks, thanks_font, WIDTH - 160)
    y = 380
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=thanks_font)
        lw = bbox[2] - bbox[0]
        draw.text(((WIDTH - lw) // 2, y), line, font=thanks_font, fill=text_color)
        y += bbox[3] - bbox[1] + 16

    y += 60

    # CTA 버튼
    cta_font = load_font(48, bold=True)
    cta_text = data.get("cta", "팔로우하기")
    bbox = draw.textbbox((0, 0), cta_text, font=cta_font)
    btn_w = bbox[2] - bbox[0] + 80
    btn_h = bbox[3] - bbox[1] + 40
    btn_x = (WIDTH - btn_w) // 2
    btn_y = y
    draw.rounded_rectangle(
        [btn_x, btn_y, btn_x + btn_w, btn_y + btn_h],
        radius=12, fill=accent,
    )
    draw.text((btn_x + 40, btn_y + 20), cta_text, font=cta_font, fill=bg)

    # 부가 안내
    sub_font = load_font(30)
    sub = data.get("sub", "저장 & 공유도 큰 힘이 됩니다!")
    y = btn_y + btn_h + 60
    bbox = draw.textbbox((0, 0), sub, font=sub_font)
    sw = bbox[2] - bbox[0]
    draw.text(((WIDTH - sw) // 2, y), sub, font=sub_font, fill=text_color)

    # 계정명
    handle_font = load_font(34, bold=True)
    handle = data.get("handle", "@your_account")
    y += 80
    bbox = draw.textbbox((0, 0), handle, font=handle_font)
    hw = bbox[2] - bbox[0]
    draw.text(((WIDTH - hw) // 2, y), handle, font=handle_font, fill=accent)

    # 페이지 표시
    page_font = load_font(28)
    draw.text((WIDTH // 2 - 20, HEIGHT - 150), "5 / 5", font=page_font, fill=text_color)

    return img
