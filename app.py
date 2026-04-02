from flask import Flask, request, jsonify
import psycopg2
from psycopg2.extras import RealDictCursor

app = Flask(__name__)

# Configuración de conexión a la base de datos PostgreSQL
DB_HOST = "localhost"
DB_NAME = "escuela"
DB_USER = "postgres" # Cambia esto por tu usuario de postgres
DB_PASS = "123" # Cambia esto por tu contraseña de postgres

def get_db_connection():
    conn = psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASS
    )
    return conn

# Endpoint GET /estudiantes para consultar todos los registros
@app.route('/estudiantes', methods=['GET'])
def obtener_estudiantes():
    try:
        conn = get_db_connection()
        # RealDictCursor nos permite obtener los resultados como diccionarios
        cursor = conn.cursor(cursor_factory=RealDictCursor) 
        
        cursor.execute('SELECT * FROM estudiantes;')
        estudiantes = cursor.fetchall()
        
        cursor.close()
        conn.close()
        
        return jsonify(estudiantes), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Endpoint POST /estudiantes para agregar registros
@app.route('/estudiantes', methods=['POST'])
def agregar_estudiante():
    try:
        # Obtenemos los datos enviados en formato JSON
        datos = request.get_json()
        nombre = datos['nombre']
        carrera = datos['carrera']
        semestre = datos['semestre']
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Insertamos los datos en la tabla
        query = 'INSERT INTO estudiantes (nombre, carrera, semestre) VALUES (%s, %s, %s)'
        cursor.execute(query, (nombre, carrera, semestre))
        
        # Guardamos los cambios
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({"mensaje": "Estudiante registrado exitosamente"}), 201
    except KeyError:
        return jsonify({"error": "Faltan datos requeridos (nombre, carrera o semestre)"}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    # El servidor correrá en el puerto 5000 con modo debug activado
    app.run(debug=True)