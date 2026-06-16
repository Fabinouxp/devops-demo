from flask import Flask, request, redirect, render_template
import psycopg2

app = Flask(__name__)

def get_connection():
    return psycopg2.connect(
        host="db",
        database="devopsdb",
        user="admin",
        password="password123"
    )

def get_users():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT id, nom FROM utilisateurs ORDER BY id")

    users = cur.fetchall()

    cur.close()
    conn.close()

    return users

@app.route("/")
def home():

    users = get_users()

    return render_template(
        "index.html",
        users=users
    )

    
@app.route("/add", methods=["POST"])
def add_user():

    nom = request.form["nom"]

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO utilisateurs (nom) VALUES (%s)",
        (nom,)
    )

    conn.commit()

    cur.close()
    conn.close()

    return redirect("/")
@app.route("/delete/<int:user_id>", methods=["POST"])
def delete_user(user_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM utilisateurs WHERE id = %s",
        (user_id,)
    )

    conn.commit()

    cur.close()
    conn.close()

    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)