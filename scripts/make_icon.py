"""Build assets/Clipdown.icns from a 1024px PNG render of assets/clipdown-icon.svg.

Usage: make_icon.py <rendered-1024.png> <out.icns>
Render the SVG first with:  qlmanage -t -s 1024 -o <dir> assets/clipdown-icon.svg
Quick Look paints an opaque white background, so this script clips the render to
the icon's rounded tile (rx=228 on a 1024 canvas) to restore transparent corners.
"""
import subprocess, sys, tempfile, pathlib
from PySide6.QtCore import Qt, QRectF
from PySide6.QtGui import QGuiApplication, QImage, QPainter, QPainterPath

src, out = sys.argv[1], sys.argv[2]
app = QGuiApplication([])

base = QImage(src).convertToFormat(QImage.Format_ARGB32)
tile = QImage(1024, 1024, QImage.Format_ARGB32)
tile.fill(Qt.transparent)
p = QPainter(tile)
p.setRenderHint(QPainter.Antialiasing)
clip = QPainterPath()
clip.addRoundedRect(QRectF(0.75, 0.75, 1022.5, 1022.5), 227.5, 227.5)
p.setClipPath(clip)
p.drawImage(0, 0, base)
p.end()

iconset = pathlib.Path(tempfile.mkdtemp()) / "Clipdown.iconset"
iconset.mkdir()
for size in (16, 32, 128, 256, 512):
    for scale, suffix in ((1, ""), (2, "@2x")):
        px = size * scale
        img = tile.scaled(px, px, Qt.IgnoreAspectRatio, Qt.SmoothTransformation)
        img.save(str(iconset / f"icon_{size}x{size}{suffix}.png"))
subprocess.run(["iconutil", "-c", "icns", str(iconset), "-o", out], check=True)
print("wrote", out)
