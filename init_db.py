import sqlite3

conn = sqlite3.connect("citas.db")
cursor = conn.cursor()

# Crear tabla si no existe
cursor.execute("""
CREATE TABLE IF NOT EXISTS pacientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    mascota TEXT NOT NULL,
    propietario TEXT NOT NULL,
    especie TEXT,
    fecha TEXT NOT NULL
)
""")

# Insertar datos de prueba
citas = [
    ("Firulais", "Juan Pérez", "Perro", "2026-04-25"),
    ("Mishi", "Ana López", "Gato", "2026-04-26"),
    ("Rocky", "Carlos Gómez", "Perro", "2026-04-27")
]

cursor.executemany(
    "INSERT INTO pacientes (mascota, propietario, especie, fecha) VALUES (?, ?, ?, ?)",
    citas
)

conn.commit()
cursor.close()
conn.close()

print("Base de datos inicializada con citas de prueba.")
