# Builds media/qs-surface.jpg, qs-ideas.jpg and qs-patterns.jpg, the phone screens in the Quiet Surface panel,
# from the app's simulator captures (1320x2868, light mode). Adds the camera cutout, which captures leave out,
# and swaps the green charging battery for a plain one. Nothing in the app itself is changed.
#   python3 scripts/qs-screens.py
from pathlib import Path
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent.parent
RAW = HERE.parent / 'quiet-surface/design/refresh-v2/shots'
INK = (0, 0, 0)

for name, src in (('surface', 'app-ios-surface-light'), ('ideas', 'app-ios-ideas-light'), ('patterns', 'app-ios-patterns-light')):
    im = Image.open(RAW / f'{src}.png').convert('RGB')
    assert im.size == (1320, 2868), im.size
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((471, 42, 849, 153), 56, fill=INK)                       # camera cutout
    d.rectangle((1095, 66, 1215, 130), fill=im.getpixel((20, 400)))              # battery, plain
    d.rounded_rectangle((1104, 79, 1184, 117), 12, outline=(150, 148, 145), width=3)
    d.rounded_rectangle((1110, 85, 1178, 111), 7, fill=INK)
    d.rounded_rectangle((1188, 91, 1193, 105), 2, fill=(150, 148, 145))
    im.resize((780, round(2868 * 780 / 1320)), Image.LANCZOS).save(HERE / f'media/qs-{name}.jpg', quality=90)
