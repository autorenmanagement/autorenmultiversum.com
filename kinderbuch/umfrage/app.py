from flask import Flask, request, render_template_string
import csv
from datetime import datetime

app = Flask(__name__)

# Route für die Startseite (lädt die HTML-Datei)
@app.route('/')
def index():
    with open('index.html', 'r', encoding='utf-8') as f:
        return f.read()

# Route für das Absenden des Formulars
@app.route('/submit', methods=['POST'])
def submit():
    # Daten aus dem HTML-Formular abgreifen
    feedback_data = {
        'zeitpunkt': datetime.now().strftime('%d.%m.%Y %H:%M:%S'),
        'name': request.form.get('name'),
        'frage1': request.form.get('frage1'),
        'frage2': request.form.get('frage2'),
        'frage3': request.form.get('frage3'),
        'frage4': request.form.get('frage4'),
        'bewertung': request.form.get('bewertung')
    }

    # Daten in die CSV-Datei schreiben (Excel-Format)
    with open('leser_feedback.csv', 'a', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=feedback_data.keys(), delimiter=';')
        # Falls die Datei neu ist, Kopfzeile schreiben
        if f.tell() == 0:
            writer.writeheader()
        writer.writerow(feedback_data)

    # Das „Dankeschön“ auf dem Bildschirm (Musketier-Style)
    return render_template_string('''
        <div style="text-align: center; font-family: sans-serif; padding: 50px;">
            <h1 style="color: #27ae60;">⚔️ Nachricht abgesichert, Musketier! ⚔️</h1>
            <p style="font-size: 18px;">Hey {{ name }}, danke für deine Einsendung! Dein Feedback ist sicher bei mir im Verlags-Treuhandkonto gelandet.</p>
            <p>Du bist jetzt im Lostopf fürs Phantasialand. Mach das Handy aus und genieß den Tag!</p>
            <a href="/" style="color: #2980b9; font-weight: bold; text-decoration: none;">&larr; Zurück zum Buch</a>
        </div>
    ''', name=feedback_data['name'])

if __name__ == '__main__':
    app.run(debug=True)
