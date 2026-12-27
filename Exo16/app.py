# Serveur Flask + MySQL (TP7) (voir slide 97)
from flask import Flask, render_template, request, redirect
# Step_1 : importer le connecteur MySQL (voir slide 98)
from flaskext.mysql import MySQL

app = Flask(__name__)
# Step_2 : créer l'objet MySQL (voir slide 99)
mysql = MySQL()

# Step_4 : paramètres du serveur SGBD (voir slide 101)
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
app.config['MYSQL_DATABASE_PORT'] = 3306
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = 'pass_root'
app.config['MYSQL_DATABASE_DB'] = 'db_persons'

# Step_3 : lier MySQL à l'application (voir slide 100)
mysql.init_app(app)
# Garder les accents et l'ordre des clés dans le JSON
app.json.ensure_ascii = False
app.json.sort_keys = False


# Affiche le formulaire Add (voir slide 107)
@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')


# Insertion d'une personne (voir slide 108)
@app.route('/addPerson', methods=['POST'])
def doAddPerson():
    # Récupération des données du formulaire (voir slide 108)
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']
    # Connexion à la base et création d'un curseur (voir slide 108)
    conn = mysql.connect()
    cursor = conn.cursor()
    # Dernier id utilisé (0 si la table est vide) (voir slide 46)
    cursor.execute('SELECT IFNULL(MAX(id), 0) FROM person')
    new_ID = cursor.fetchall()[0][0] + 1
    # Requête paramétrée (protège contre l'injection SQL) (voir slide 108)
    cursor.execute('INSERT INTO person VALUES (%s, %s, %s, %s)',
                   (new_ID, nom, prenom, points))
    # Valider puis fermer (voir slide 108)
    conn.commit()
    cursor.close()
    conn.close()
    return redirect('/')


# Affiche le formulaire Update (voir slide 107)
@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')


# Mise à jour d'une personne (les deux écritures de l'énoncé sont acceptées) (voir slide 112)
@app.route('/updatePerson', methods=['POST'])
@app.route('/updatePersons', methods=['POST'])
def doUpdatePerson():
    # Données du formulaire (voir slide 108)
    id = request.form['valId']
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']
    conn = mysql.connect()
    cursor = conn.cursor()
    # Modifier la ligne qui a cet id (voir slide 46)
    cursor.execute('UPDATE person SET nom=%s, prenom=%s, points=%s WHERE id=%s',
                   (nom, prenom, points, id))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect('/')


# Affiche le formulaire Delete (voir slide 107)
@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')


# Suppression d'une personne (voir slide 112)
@app.route('/deletePerson', methods=['POST'])
def deletePerson():
    # id saisi dans le formulaire (voir slide 108)
    id = request.form['valId']
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM person WHERE id=%s', (id,))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect('/')


# Lit toutes les personnes de la table (voir slide 103)
def lire_personnes():
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute('SELECT id, nom, prenom, points FROM person ORDER BY id')
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data


# Page d'accueil : tableau des personnes (voir slide 103)
@app.route('/')
def index():
    return render_template('index.html', data=lire_personnes())


# Données au format JSON (/dataJson et /dateJson figurent dans l'énoncé)
@app.route('/dataJson')
@app.route('/dateJson')
def dataJson():
    # Transformer chaque tuple en dictionnaire (voir slide 103)
    personnes = [{'id': p[0], 'nom': p[1], 'prenom': p[2], 'points': p[3]}
                 for p in lire_personnes()]
    return render_template('dataJson.html', data=personnes)


# Lancement du serveur sur le port 5000 (voir slide 97)
if __name__ == '__main__':
    app.run(port=5000, debug=True)
