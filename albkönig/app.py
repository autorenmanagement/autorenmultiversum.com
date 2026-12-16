from flask import Flask, render_template_string

app = Flask(__name__)

# Die mit Python gesteuerte Art-Déco-Blaupause für den ALBKÖNIG
html_content = """
<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Der Albkönig - Das gemeinsame Kinderbuch-Projekt</title>
    <link href="https://googleapis.com" rel="stylesheet">
    <style>
        :root {
            --bg-color: #0b1a30; /* Tiefes, märchenhaftes Nachtblau */
            --box-bg: #132743; /* Magisches Dunkelblau für Panels */
            --gold: #dfb15b; /* Edles Art-Déco-Gold für Rahmen und Kronen */
            --gold-dim: #a37f3d;
            --text-light: #e6f0fa;
            --cyan-glow: #70e000; /* Magisches Elfen-Grün für Akzente */
            --error-red: #ff4d6d;
        }

        body {
            background-color: var(--bg-color);
            color: var(--text-light);
            font-family: 'Montserrat', sans-serif;
            margin: 0;
            padding: 0;
        }

        .deco-wrapper {
            border: 4px double var(--gold);
            max-width: 1100px;
            margin: 40px auto;
            padding: 40px;
            background-color: #071120;
            box-shadow: 0 0 35px rgba(223, 177, 91, 0.2);
        }

        header {
            text-align: center;
            border-bottom: 2px solid var(--gold);
            padding-bottom: 30px;
            margin-bottom: 40px;
        }

        h1 {
            font-family: 'Cinzel', serif;
            color: var(--gold);
            font-size: 3em;
            letter-spacing: 5px;
            margin: 0 0 10px 0;
            text-transform: uppercase;
        }

        h2 {
            font-family: 'Cinzel', serif;
            color: var(--gold);
            font-size: 1.6em;
            letter-spacing: 2px;
            margin-top: 50px;
            border-bottom: 1px solid var(--gold-dim);
            padding-bottom: 10px;
            text-align: left;
        }

        .tagline {
            font-style: italic;
            color: #a3b18a;
            font-size: 1.2em;
            max-width: 850px;
            margin: 0 auto;
            line-height: 1.6;
        }

        .audio-section {
            background: linear-gradient(135deg, #071120 0%, #132743 100%);
            border: 2px solid var(--gold);
            padding: 30px;
            margin: 40px 0;
            text-align: center;
        }

        audio {
            width: 80%;
            margin-top: 15px;
            filter: sepia(20%) hue-rotate(180deg) saturate(200%) invert(90%);
        }

        .grid-two {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 25px;
            margin-top: 25px;
        }

        .panel {
            background-color: var(--box-bg);
            border: 1px solid var(--gold-dim);
            padding: 25px;
            text-align: left;
            position: relative;
        }

        .panel::before {
            content: '';
            position: absolute;
            top: 5px; left: 5px; right: 5px; bottom: 5px;
            border: 1px rgba(223, 177, 91, 0.15) dashed;
            pointer-events: none;
        }

        .panel h3 {
            color: var(--gold);
            font-family: 'Cinzel', serif;
            margin-top: 0;
            letter-spacing: 1px;
            border-bottom: 1px rgba(223, 177, 91, 0.3) solid;
            padding-bottom: 5px;
        }

        .highlight-magic {
            color: var(--cyan-glow);
            font-weight: 600;
        }

        .center-quote {
            font-family: 'Cinzel', serif;
            font-size: 1.5em;
            color: var(--gold);
            margin: 50px 0;
            padding: 20px;
            border-top: 1px solid var(--gold);
            border-bottom: 1px solid var(--gold);
            letter-spacing: 3px;
            text-transform: uppercase;
        }

        .btn-container {
            text-align: center;
            margin-top: 50px;
        }

        .btn-amazon {
            display: inline-block;
            background-color: transparent;
            color: var(--gold);
            border: 2px solid var(--gold);
            padding: 20px 45px;
            font-family: 'Cinzel', serif;
            font-size: 1.3em;
            letter-spacing: 2px;
            text-decoration: none;
            text-transform: uppercase;
            transition: all 0.3s ease;
        }

        .btn-amazon:hover {
            background-color: var(--gold);
            color: #071120;
            box-shadow: 0 0 25px var(--gold);
            cursor: pointer;
        }

        p, li {
            line-height: 1.7;
            font-weight: 300;
        }
        
        ul {
            padding-left: 20px;
        }
    </style>
</head>
<body>

    <div class="deco-wrapper">
        <header>
            <h1>Der Albkönig</h1>
            <div class="tagline">
                Ein zeitloses, bildgewaltiges Kinderbuch-Projekt über Mut, uralte Mythen und die Kraft des Zusammenhalts. Wo kindliche Entdeckerlust auf die verborgenen Geheimnisse der Natur prallt.
            </div>
        </header>

        <div class="audio-section">
            <h3 style="font-family: 'Cinzel', serif; color: var(--gold); margin: 0;">🎙️ Die Hör-Station: Einblicke in die Entstehung</h3>
            <p>Lauschen Sie der 6-minütigen Audio-Zusammenfassung direkt aus der kreativen Schreibwerkstatt unseres Verlags.</p>
            <audio controls src="/static/audio/albkoenig_audio.mp3"></audio>
        </div>

        <h2>Die Architektur des Märchens</h2>
        <div class="grid-two">
            <div class="panel">
                <h3 style="color: var(--error-red);">❌ Das Vergessen alter Sagen</h3>
                <p><strong>Die graue Realität:</strong> Moderne Bildschirme, die die kindliche Fantasie einengen, und uralte Legenden, die im Rauschen des Alltags langsam verblassen.</p>
            </div>
            <div class="panel">
                <h3 style="color: var(--cyan-glow);">⚡ Das magische Erwachen</h3>
                <p><strong>Lebendige Welten:</strong> Geschichten, die nicht nur gelesen, sondern durch atmosphärisches Worldbuilding im Kopf der Kinder als echtes Abenteuer lebendig werden.</p>
            </div>
        </div>

        <h2>Der Fahrplan zum fertigen Manuskript</h2>

        <div class="grid-two">
            <div class="panel">
                <h3>🌲 Schritt 1: Die magische Kernidee</h3>
                <p><strong>Das Fundament:</strong> Ein einziger, funkelnder Satz, der das Herz der Geschichte einfängt und als Kompass für das gesamte Projekt dient.</p>
            </div>

            <div class="panel">
                <h3>🗺️ Schritt 2: Das Worldbuilding der Schwäbischen Alb</h3>
                <p><strong>Sinnes-Erlebnisse:</strong> Die geheimnisvollen Höhlen, der Duft von feuchtem Moos und das Rascheln der alten Buchenwälder werden mit allen fünf Sinnen erlebbar gemacht.</p>
            </div>
        </div>

        <div class="grid-two">
            <div class="panel">
                <h3>👑 Schritt 3: Vielschichtige Charaktere</h3>
                <p><strong>Keine makellosen Helden:</strong> Unsere kleinen Protagonisten haben Ängste und Schwächen, wachsen aber durch <span class="highlight-magic">Resilienz und bedingungslosen Zusammenhalt</span> über sich hinaus.</p>
            </div>

            <div class="panel">
                <h3>⏳ Schritt 4: Die dramaturgische Struktur</h3>
                <p><strong>Spannung ohne Hänger:</strong> Ein durchdachter Szenenplan sorgt dafür, dass die jungen Leser von der ersten bis zur letzten Seite mitfiebern können.</p>
            </div>
        </div>

        <div class="grid-two">
            <div class="panel">
                <h3>✍️ Schritt 5: Die kreative Teamarbeit</h3>
                <p><strong>Mensch & Mentor:</strong> Das flüssige Schreiben der Rohfassung, bei dem die Geschichten aus der eigenen Feder im Dialog mit modernster Technologie geschliffen werden.</p>
            </div>

            <div class="panel">
                <h3>📂 Schritt 6: Die Software-Magie</h3>
                <p><strong>Ein-Klick-Automatisierung via Albkoenig_Starten.bat:</strong> Kein langes Suchen in Ordnern. Ein Doppelklick öffnet sofort das Manuskript im Vollbildmodus und startet das Text-to-Speech-System zum feinsinnigen Gegenlesen.</p>
            </div>
        </div>

        <div class="center-quote">
            „Für die großen und kleinen Träumer“
        </div>

        <h2>Das vollendete Werk</h2>
        <div class="panel" style="background: linear-gradient(135deg, #132743 0%, #071120 100%);">
            <h3>📖 Bereit für den Buchhandel</h3>
            <p>Ein mutiges, zeitloses Geschenk an die nächste Generation, das zeigt, dass man mit einem treuen Freund an der Hand jeden Sturm des Lebens überstehen kann.</p>
        </div>

        <div class="btn-container">
            <!-- Späteren Amazon-Link eintragen oder durch Verlags-Link ersetzen -->
            <a href="#" target="_blank" class="btn-amazon">Projekt unterstützen / Vorbestellen</a>
        </div>
    </div>

</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(html_content)

if __name__ == '__main__':
    app.run(debug=True)
