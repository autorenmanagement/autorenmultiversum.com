import time  # Das ist ein eingebautes Python-Modul für Zeitfunktionen
from datetime import datetime  # Damit können wir die Uhrzeit lesen

print("Python-Steuerung gestartet... Drücken Sie STRG+C im schwarzen Fenster, um zu stoppen.")

# Eine Endlosschleife: Python wiederholt das Folgende nun immer und immer wieder
while True:
    # 1. Die aktuelle Uhrzeit auf dem PC auslesen (Stunden:Minuten:Sekunden)
    uhrzeit_jetzt = datetime.now().strftime("%H:%M:%S")
    
    # 2. Den HTML-Text mit der Live-Uhrzeit füllen
    html_inhalt = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Meine Live-Uhr</title>
        <meta http-equiv="refresh" content="1"> <!-- Der Browser lädt sich jede Sekunde neu -->
        <style>
            body {{ font-family: Arial, sans-serif; text-align: center; background-color: #2c3e50; color: white; padding-top: 100px; }}
            .uhr-box {{ font-size: 80px; background-color: #34495e; display: inline-block; padding: 20px 50px; border-radius: 15px; box-shadow: 0 10px 20px rgba(0,0,0,0.3); }}
            h1 {{ color: #1abc9c; }}
        </style>
    </head>
    <body>
        <h1>Meine von Python gesteuerte Live-Uhr</h1>
        <div class="uhr-box">{uhrzeit_jetzt}</div>
        <p>Python schreibt jede Sekunde die neue Uhrzeit in die Datei.</p>
    </body>
    </html>
    """
    
    # 3. Die index.html Datei blitzschnell neu schreiben
    with open("index.html", "w", encoding="utf-8") as datei:
        datei.write(html_inhalt)
        
    # 4. Genau 1 Sekunde warten, bevor die Schleife von vorne beginnt
    time.sleep(1)
