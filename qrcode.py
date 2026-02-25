import qrcode
from qrcode.constants import ERROR_CORRECT_H
from PIL import Image

# Daten für den QR-Code
data = "https://www.bild.de"

# QR-Code konfigurieren
qr = qrcode.QRCode(
    version=None,  # automatisch anpassen
    error_correction=ERROR_CORRECT_H,  # bessere  fehlerkorrektur
    box_size=12,  # Größe der einzelnen Kästchen
    border=4  # Randgröße (Standard ist 4 also deswegen habe ich mich dafur entschieden )
)

qr.add_data(data)
qr.make(fit=True)

# QR-Code Bild erstellen mit Farben
img = qr.make_image()
img.save("bildqr.png")
