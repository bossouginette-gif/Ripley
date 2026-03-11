from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# 1. ACCUEIL : Affiche l'application
@app.route('/')
def home():
    return render_template('index.html')

# 2. LOGIQUE : Calcule et génère la facture
@app.route('/generer_facture', methods=['POST'])
def generer():
    try:
        # On récupère les données envoyées par l'interface
        data = request.form

        # Conversion des données avec gestion des erreurs
        prix_ht = float(data.get('prix_ht', 0))
        taux_tva = float(data.get('taux_tva', 20))

        # Le calcul automatique (le cerveau de l'app)
        montant_tva = prix_ht * (taux_tva / 100)
        total_ttc = prix_ht + montant_tva

        # On renvoie une réponse HTML stylisée
        return f"""
        <html>
            <body style="font-family:sans-serif; padding:40px; text-align:center;">
                <div style="border:2px solid #2563eb; padding:20px; border-radius:10px; display:inline-block;">
                    <h2 style="color:#2563eb;">Facture créée avec succès !</h2>
                    <p>Client : <b>{data.get('client_nom', 'Non spécifié')}</b></p>
                    <p>Total HT : {prix_ht:.2f}€</p>
                    <p>TVA ({taux_tva}%) : {montant_tva:.2f}€</p>
                    <hr>
                    <h1 style="margin:0;">Total TTC : {total_ttc:.2f}€</h1>
                </div>
                <br><br>
                <a href="/" style="text-decoration:none; color:gray;">← Créer une autre facture</a>
            </body>
        </html>
        """

    except Exception as e:
        return f"Erreur : {str(e)}", 400

if __name__ == '__main__':
    app.run(debug=True)
      
