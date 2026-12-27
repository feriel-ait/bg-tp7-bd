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
    return redirect('formAdd')


# Lancement du serveur sur le port 5000 (voir slide 97)
if __name__ == '__main__':
    app.run(port=5000, debug=True)
