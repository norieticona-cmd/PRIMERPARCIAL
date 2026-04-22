from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("citas.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def agenda():
    conn = get_db()
    citas = conn.execute("SELECT * FROM pacientes").fetchall()
    conn.close()
    return render_template("agenda.html", citas=citas)

@app.route("/agendar", methods=["GET", "POST"])
def agendar():
    if request.method == "POST":
        mascota = request.form["mascota"]
        propietario = request.form["propietario"]
        especie = request.form["especie"]
        fecha = request.form["fecha"]

        conn = get_db()
        conn.execute(
            "INSERT INTO pacientes (mascota, propietario, especie, fecha) VALUES (?, ?, ?, ?)",
            (mascota, propietario, especie, fecha)
        )
        conn.commit()
        conn.close()
        return redirect(url_for("agenda"))
    return render_template("agendar.html")

@app.route("/modificar/<int:id>", methods=["GET", "POST"])
def modificar(id):
    conn = get_db()
    cita = conn.execute("SELECT * FROM pacientes WHERE id=?", (id,)).fetchone()

    if request.method == "POST":
        mascota = request.form["mascota"]
        propietario = request.form["propietario"]
        especie = request.form["especie"]
        fecha = request.form["fecha"]

        conn.execute(
            "UPDATE pacientes SET mascota=?, propietario=?, especie=?, fecha=? WHERE id=?",
            (mascota, propietario, especie, fecha, id)
        )
        conn.commit()
        conn.close()
        return redirect(url_for("agenda"))

    conn.close()
    return render_template("modificar.html", cita=cita)

@app.route("/cancelar/<int:id>", methods=["GET", "POST"])
def cancelar(id):
    conn = get_db()
    cita = conn.execute("SELECT * FROM pacientes WHERE id=?", (id,)).fetchone()

    if request.method == "POST":
        conn.execute("DELETE FROM pacientes WHERE id=?", (id,))
        conn.commit()
        conn.close()
        return redirect(url_for("agenda"))

    conn.close()
    return render_template("cancelar.html", cita=cita)

if __name__ == "__main__":
    app.run(debug=True)
