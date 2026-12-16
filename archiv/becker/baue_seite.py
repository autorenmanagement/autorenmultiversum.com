import json
import os

# 1. Zauber-Notizzettel laden
with open("autoren.json", "r", encoding="utf-8") as f:
    daten = json.load(f)

html_pfad = os.path.join("nike", "autorenverzeichnis.html")
print("Starte vollautomatisches Übersetzungs-Update...")

# 2. Webseite laden
with open(html_pfad, "r", encoding="utf-8") as f:
    html_code = f.read()

# 3. Schleife über alle Autoren
for autor in daten["autoren"]:
    print(f"Befülle alle Sprachen für: {autor['name']}")
    
    # Wir suchen das Standard-Textfeld des Autors
    altes_feld = f'id="desc-{autor["id"]}"'
    
    # Wenn wir das Feld finden, bauen wir die dreisprachige Struktur hinein
    if altes_feld in html_code:
        # Wir bereiten den dreisprachigen Block vor
        text_en_inhalt = autor.get("text_en", "English translation coming soon...")
        text_pl_inhalt = autor.get("text_pl", "Polskie tłumaczenie wkrótce...")
        
        dreisprachiger_block = (
            f'id="desc-{autor["id"]}">{autor["text_de"]}</p>\n'
            f'                <p id="desc-{autor["id"]}-en" style="display:none;">{text_en_inhalt}</p>\n'
            f'                <p id="desc-{autor["id"]}-pl" style="display:none;">{text_pl_inhalt}'
        )
        
        # Um zu verhindern, dass sich Texte bei jedem Start verdoppeln, 
        # reinigen wir vorherige Python-Durchläufe sauber ab.
        # Wir ersetzen einfach den Text direkt bis zum schließenden </p>
        start_suchtext = f'id="desc-{autor["id"]}">'
        teil_1, rest = html_code.split(start_suchtext, 1)
        alter_inhalt, teil_2 = rest.split('</p>', 1)
        
        # Jetzt setzen wir den frischen, dreisprachigen Block ein
        html_code = teil_1 + start_suchtext + dreisprachiger_block + teil_2

# 4. Speichern
with open(html_pfad, "w", encoding="utf-8") as f:
    f.write(html_code)

print("✨ Sensationell! Python hat die Sprachboxen für alle Autoren vollautomatisch erzeugt!")
