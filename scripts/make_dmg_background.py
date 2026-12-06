"""Generate the DMG window background (660x400 points, saved 1320x800 px at 144 dpi) with a drag-to-Applications arrow."""
import sys
from PySide6.QtCore import Qt, QPointF
from PySide6.QtGui import QColor, QFont, QGuiApplication, QImage, QPainter, QPen, QPolygonF

W, H = 660, 400
out = sys.argv[1] if len(sys.argv) > 1 else "docs/dmg-background.png"

app = QGuiApplication([])
SCALE = 2  # draw at 2x so it is sharp on Retina; Finder shows it at 660x400 points
img = QImage(W * SCALE, H * SCALE, QImage.Format_ARGB32)
img.setDevicePixelRatio(SCALE)
# 144 dpi: Finder sizes DMG backgrounds from the PNG dpi (72 dpi = 1x, 144 dpi = 2x)
img.setDotsPerMeterX(5669)
img.setDotsPerMeterY(5669)
img.fill(QColor("#f5f5f7"))
p = QPainter(img)
p.setRenderHint(QPainter.Antialiasing)

# Title
p.setPen(QColor("#1d1d1f"))
f = QFont("Helvetica Neue"); f.setPixelSize(26); f.setBold(True); p.setFont(f)
p.drawText(0, 36, W, 40, Qt.AlignCenter, "Install Clipdown")
f = QFont("Helvetica Neue"); f.setPixelSize(15); p.setFont(f)
p.setPen(QColor("#6e6e73"))
p.drawText(0, 84, W, 26, Qt.AlignCenter, "Drag Clipdown into the Applications folder")

# Arrow between the two icons (icons sit at x=180 and x=480, y=190)
pen = QPen(QColor("#86868b"), 5, Qt.SolidLine, Qt.RoundCap)
p.setPen(pen)
p.drawLine(255, 190, 385, 190)
p.setBrush(QColor("#86868b"))
p.drawPolygon(QPolygonF([QPointF(405, 190), QPointF(380, 175), QPointF(380, 205)]))
p.end()
img.save(out)
print("wrote", out)
