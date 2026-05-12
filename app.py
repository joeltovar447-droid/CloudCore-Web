from flask import Flask, render_template, request, redirect
import sqlite3
import random #
app = Flask(__name__)
# Función para cargar tu archivo .sql automáticamente
def inicializar_db():
    try:
        conn = sqlite3.connect('securecore.db')
        with open('database.sql', 'r') as f:
            conn.executescript(f.read())
        conn.close()
    except Exception as e:
        print(f"Nota: La base de datos ya estaba lista o hubo un error: {e}")

# Llamamos a la función justo aquí
inicializar_db()
def obtener_datos_db():
    conn = sqlite3.connect('securecore.db')
    conn.row_factory = sqlite3.Row 
    cursor = conn.cursor()
    
    # Consultamos tu tabla real 'activos'
    cursor.execute("SELECT id, nombre FROM activos")
    filas = cursor.fetchall()
    
    datos_monitoreo = []
    for fila in filas:
        # Lógica de monitoreo: simula si el servidor está activo
        estado = "En línea" if random.random() > 0.2 else "Caído"
        
        datos_monitoreo.append({
            'id': fila['id'],
            'nombre': fila['nombre'],
            'estado': estado
        })
    
    conn.close()
    return datos_monitoreo # Asegúrate de que esta línea esté alineada con 'conn = sqlite3...' })
    
    conn.close()
    return datos_monitoreo
@app.route('/')
def dashboard():
    servidores = obtener_datos_db()
    # Pasamos los datos reales de la DB al HTML
    return render_template('dashboard.html', lista=servidores)
@app.route('/agregar', methods=['POST'])
def agregar_activo():
    # Capturamos los datos del formulario web
    nuevo_id = request.form['id']
    nuevo_nombre = request.form['nombre']
    
    conn = sqlite3.connect('securecore.db')
    cursor = conn.cursor()
    
    # Insertamos los datos en tu tabla 'activos'
    cursor.execute("INSERT INTO activos (id, nombre) VALUES (?, ?)", (nuevo_id, nuevo_nombre))
    
    conn.commit()
    conn.close()
    
    # Al terminar, nos regresa al Dashboard
    return redirect('/')
if __name__ == '__main__':
    app.run(debug=True)

