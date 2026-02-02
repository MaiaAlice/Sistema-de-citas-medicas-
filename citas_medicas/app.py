from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",   # poné tu contraseña si usás
        database="citas_medicas"
    )

@app.route("/")
def index():
    db = get_db()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM citas")
    citas = cursor.fetchall()

    db.close()
    return render_template("index.html", citas=citas)

# ➕ NUEVA CITA
@app.route("/nueva_cita", methods=["POST"])
def nueva_cita():
    paciente_nombre = request.form.get("paciente_nombre")
    paciente_cedula = request.form.get("paciente_cedula")
    doctor_nombre = request.form.get("doctor_nombre")
    doctor_especialidad = request.form.get("doctor_especialidad")
    fecha = request.form.get("fecha")
    hora = request.form.get("hora")

    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        INSERT INTO citas 
        (paciente_nombre, paciente_cedula, doctor_nombre, doctor_especialidad, fecha, hora)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (paciente_nombre, paciente_cedula, doctor_nombre, doctor_especialidad, fecha, hora))

    db.commit()
    db.close()

    return redirect(url_for("index"))

# ✏️ FORMULARIO EDITAR CITA
@app.route("/editar/<int:id>")
def editar(id):
    db = get_db()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM citas WHERE id = %s", (id,))
    cita = cursor.fetchone()

    db.close()
    return render_template("editar_cita.html", cita=cita)

# 💾 GUARDAR CAMBIOS
@app.route("/actualizar/<int:id>", methods=["POST"])
def actualizar(id):
    paciente_nombre = request.form.get("paciente_nombre")
    paciente_cedula = request.form.get("paciente_cedula")
    doctor_nombre = request.form.get("doctor_nombre")
    doctor_especialidad = request.form.get("doctor_especialidad")
    fecha = request.form.get("fecha")
    hora = request.form.get("hora")

    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        UPDATE citas SET
        paciente_nombre=%s,
        paciente_cedula=%s,
        doctor_nombre=%s,
        doctor_especialidad=%s,
        fecha=%s,
        hora=%s
        WHERE id=%s
    """, (paciente_nombre, paciente_cedula, doctor_nombre,
          doctor_especialidad, fecha, hora, id))

    db.commit()
    db.close()

    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)