#!/usr/bin/env python3
"""tux/assets/tux-icon-512.png 하나로 Windows 빌드에 쓰이는 아이콘들을 만든다.

다시 만들 때: python tux/make_icons.py  (Pillow 필요)
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "tux" / "assets" / "tux-icon-512.png"
ICO_SIZES = [(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]

ICO_TARGETS = [
    "res/icon.ico",                                   # exe·설치파일(MSI) 아이콘
    "res/tray-icon.ico",                              # 작업표시줄 트레이 아이콘
    "flutter/windows/runner/resources/app_icon.ico",  # 창 아이콘
]
PNG_TARGETS = {
    "res/icon.png": 512,
    "res/32x32.png": 32,
    "res/64x64.png": 64,
    "res/128x128.png": 128,
    "res/128x128@2x.png": 256,
    "flutter/assets/icon.png": 512,                   # 프로그램 화면 안 아이콘 (icon.svg 보다 먼저 쓰임)
}


def main() -> None:
    img = Image.open(SRC).convert("RGBA")
    for rel in ICO_TARGETS:
        img.save(ROOT / rel, format="ICO", sizes=ICO_SIZES)
        print("ico", rel)
    for rel, size in PNG_TARGETS.items():
        img.resize((size, size), Image.LANCZOS).save(ROOT / rel, format="PNG")
        print("png", rel, size)
    # 설치판(MSI)은 assets/icon.png 를 안 넣을 수 있어서 화면 안 기본 아이콘 svg 도 TUX 이미지로 교체
    import base64, io
    buf = io.BytesIO()
    img.resize((256, 256), Image.LANCZOS).save(buf, format="PNG")
    data = base64.b64encode(buf.getvalue()).decode()
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
           'width="256" height="256" viewBox="0 0 256 256">'
           f'<image width="256" height="256" href="data:image/png;base64,{data}" '
           f'xlink:href="data:image/png;base64,{data}"/></svg>\n')
    (ROOT / "flutter/assets/icon.svg").write_text(svg, encoding="utf-8", newline="\n")
    print("svg flutter/assets/icon.svg")


if __name__ == "__main__":
    main()
