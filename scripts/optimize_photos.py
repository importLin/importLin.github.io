#!/usr/bin/env python3
"""把参会照片压成适合放网页的尺寸，并清除 EXIF（含 GPS 定位）。

用法：
    python3 scripts/optimize_photos.py ~/Desktop/照片文件夹
    python3 scripts/optimize_photos.py ~/Desktop/IMG_1234.HEIC ~/Desktop/IMG_5678.jpg

原图不会被改动，结果统一输出到 images/photos/，转成 JPEG。
输出文件名会规范化成小写、空格转连字符，方便写进 _data/photos.yml。

依赖 Pillow。注意本机装了多个 Python，只有 anaconda 那个带 Pillow，
所以 `python3` 具体指向哪个解释器会影响能否直接运行。若报缺少 Pillow，
按脚本给出的提示操作即可。

HEIC 需要额外的 pillow-heif，若未安装会跳过并提示。
"""

import sys
import pathlib

try:
    from PIL import Image, ImageOps
except ImportError:
    sys.exit(
        "找不到 Pillow。本机的 python3 可能指向了没装 Pillow 的解释器。\n"
        "任选一种：\n"
        "  1) 用已装好 Pillow 的解释器直接跑：\n"
        "     ~/opt/anaconda3/bin/python3 scripts/optimize_photos.py <照片路径>\n"
        "  2) 给当前的 python3 装上：\n"
        "     python3 -m pip install Pillow\n"
    )

# 长边最大像素。网页最宽约 800px，2 倍图给高分屏用，1600 足够。
MAX_EDGE = 1600
JPEG_QUALITY = 82

REPO = pathlib.Path(__file__).resolve().parent.parent
OUT_DIR = REPO / "images" / "photos"
SUFFIXES = {".jpg", ".jpeg", ".png", ".heic", ".heif", ".webp", ".tif", ".tiff"}


def normalize_name(stem: str) -> str:
    keep = [c if (c.isalnum() or c in "-_") else "-" for c in stem.lower()]
    name = "".join(keep)
    while "--" in name:
        name = name.replace("--", "-")
    return name.strip("-") or "photo"


def collect(paths):
    files = []
    for raw in paths:
        p = pathlib.Path(raw).expanduser()
        if p.is_dir():
            files += [f for f in sorted(p.iterdir())
                      if f.is_file() and f.suffix.lower() in SUFFIXES]
        elif p.is_file():
            files.append(p)
        else:
            print(f"  跳过（找不到）: {raw}")
    return files


def process(src: pathlib.Path) -> bool:
    try:
        img = Image.open(src)
    except Exception as e:
        hint = ""
        if src.suffix.lower() in {".heic", ".heif"}:
            hint = "  → HEIC 需要先 `pip3 install pillow-heif`，或在「预览」里导出为 JPEG"
        print(f"  打不开 {src.name}: {e}{hint}")
        return False

    # 按 EXIF 方向旋正，然后丢弃所有元数据：
    # exif_transpose 之后我们只保留像素，save 时不传 exif=，GPS 等信息自然不会写入。
    img = ImageOps.exif_transpose(img)
    if img.mode not in ("RGB", "L"):
        img = img.convert("RGB")

    before_size = img.size
    img.thumbnail((MAX_EDGE, MAX_EDGE), Image.LANCZOS)

    clean = Image.new(img.mode, img.size)
    clean.putdata(list(img.getdata()))

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    dst = OUT_DIR / (normalize_name(src.stem) + ".jpg")
    n = 2
    while dst.exists():
        dst = OUT_DIR / f"{normalize_name(src.stem)}-{n}.jpg"
        n += 1

    clean.save(dst, "JPEG", quality=JPEG_QUALITY, optimize=True, progressive=True)

    kb_in = src.stat().st_size / 1024
    kb_out = dst.stat().st_size / 1024
    print(f"  {src.name}  {before_size[0]}x{before_size[1]} {kb_in:.0f}KB"
          f"  →  images/photos/{dst.name}  {clean.size[0]}x{clean.size[1]} {kb_out:.0f}KB")
    return True


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 1

    files = collect(sys.argv[1:])
    if not files:
        print("没有找到可处理的图片。")
        return 1

    print(f"处理 {len(files)} 张 → {OUT_DIR.relative_to(REPO)}/")
    ok = sum(process(f) for f in files)
    print(f"\n完成 {ok}/{len(files)} 张。接下来把文件名填进 _data/photos.yml。")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
