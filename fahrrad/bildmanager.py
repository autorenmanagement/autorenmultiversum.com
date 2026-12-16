
import os
import time
from PIL import Image

# Pfade definieren
IMAGE_DIR = "img"
MAX_SIZE = (600, 600)  # Maximale Breite/Höhe im Web
QUALITY = 85  # Gute Kompression für schnelle Ladezeiten
DPI_VALUE = (70, 70)  # Internetstandard 70 DPI

print("Fahrrad-Werkstatt Bilder-Wächter gestartet...")
print(f"Überwache den Ordner: '{IMAGE_DIR}' auf neue Smartphone-Fotos...")

# Endlosschleife zur automatischen Systemsteuerung im Hintergrund
while True:
    if os.path.exists(IMAGE_DIR):
        for dateiname in os.listdir(IMAGE_DIR):
            dateipfad = os.path.join(IMAGE_DIR, dateiname)
            
            # Nur echte Bilddateien verarbeiten, die noch nicht optimiert wurden
            if dateiname.lower().endswith(('.jpg', '.jpeg', '.png')) and not dateiname.startswith("web_"):
                try:
                    print(f"Neues Bild entdeckt: {dateiname}. Optimiere für das Internet...")
                    
                    # Bild öffnen
                    mit_bild = Image.open(dateipfad)
                    
                    # Proportionale Skalierung (Maximal 300/600 Pixel)
                    mit_bild.thumbnail(MAX_SIZE, Image.Resampling.LANCZOS)
                    
                    # Neuen Dateinamen für das vollautomatische Laden generieren
                    neuer_name = f"web_{os.path.splitext(dateiname)[0]}.jpg"
                    neuer_pfad = os.path.join(IMAGE_DIR, neuer_name)
                    
                    # Als optimiertes JPEG mit 70 DPI abspeichern
                    mit_bild.convert("RGB").save(neuer_pfad, "JPEG", quality=QUALITY, dpi=DPI_VALUE)
                    
                    # Altes schweres Originalbild löschen, um Speicherplatz zu sparen
                    mit_bild.close()
                    os.remove(dateipfad)
                    
                    print(f"Erfolgreich hochgeladen & konvertiert als: {neuer_name}")
                except Exception as e:
                    print(f"Fehler beim Verarbeiten von {dateiname}: {e}")
                    
    # Das System wartet alle 5 Sekunden unauffällig im Hintergrund auf neue Fotos
    time.sleep(5)


