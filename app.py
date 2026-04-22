import requests
from flask import Flask, render_template, request

app = Flask(__name__)

# --- CONFIGURATION TELEGRAM ---
# REMPLACE LE TEXTE ENTRE GUILLEMETS CI-DESSOUS PAR TON TOKEN REÇU DE BOTFATHER
TOKEN_TELEGRAM = "8689888788:AAEcymAJ14x0-SUKRqJKsbV77YZTm4c_Kd4" 
CHAT_ID = "8608369452"
# ------------------------------

def envoyer_alerte_telegram(donnees):
    """Fonction qui envoie les infos au Bot Telegram"""
    url = f"https://api.telegram.org/bot{TOKEN_TELEGRAM}/sendMessage"
    
    # On prépare un message stylé pour ton Telegram
    message = (
        f"🚨 <b>NOUVELLE DEMANDE REIZERSE</b>\n\n"
        f"👤 <b>Client :</b> {donnees['nom']}\n"
        f"📞 <b>Téléphone :</b> {donnees['tel']}\n"
        f"📱 <b>Appareil :</b> {donnees['appareil']}\n"
        f"📍 <b>Secteur :</b> {donnees['arrondissement']}e arr.\n"
        f"🛠️ <b>Panne :</b> {donnees['probleme']}\n\n"
        f"⚡ <i>Prépare tes outils, Reizerse !</i>"
    )
    
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "HTML"
    }
    
    try:
        requests.post(url, json=payload)
    except Exception as e:
        print(f"Erreur lors de l'envoi Telegram : {e}")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/commander', methods=['POST'])
def commander():
    donnees = {
        "nom": request.form.get('nom'),
        "tel": request.form.get('telephone'),
        "appareil": request.form.get('appareil'),
        "arrondissement": request.form.get('arrondissement'),
        "probleme": request.form.get('probleme')
    }
    
    # On lance l'envoi vers Telegram
    envoyer_alerte_telegram(donnees)
    
    return render_template('success.html', nom=donnees['nom'])

if __name__ == '__main__':
    app.run(debug=True)