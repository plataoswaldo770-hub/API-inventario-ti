from flask import Flask, jsonify, request
from datetime import datetime
import uuid

app = Flask(__name__)

# Inventario en memoria (simula nuestra base de datos)
devices = []

# ==========================================
# ENDPOINTS CRUD
# ==========================================

# 1. POST /devices (Crear un dispositivo)
@app.route('/devices', methods=['POST'])
def create_device():
    data = request.get_json()

    # Validar que se enviaron datos
    if not data:
        return jsonify({"error": "No se enviaron datos en formato JSON"}), 400

    # Validar que los campos obligatorios existan y no estén vacíos
    campos_requeridos = ['nombre', 'tipo', 'estado', 'area']
    for campo in campos_requeridos:
        if campo not in data or not str(data[campo]).strip():
            return jsonify({"error": f"El campo '{campo}' es obligatorio y no puede estar vacío"}), 400

    # Generar ID y fecha de registro automáticamente
    nuevo_dispositivo = {
        "id": str(uuid.uuid4())[:8], # Genera un ID corto alfanumérico
        "nombre": data['nombre'],
        "tipo": data['tipo'],
        "estado": data['estado'],
        "area": data['area'],
        "fecha_registro": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    devices.append(nuevo_dispositivo)
    return jsonify(nuevo_dispositivo), 201 # 201 Created

# 2. GET /devices (Obtener todos los dispositivos)
@app.route('/devices', methods=['GET'])
def get_devices():
    return jsonify(devices), 200

# 3. GET /devices/{id} (Obtener un dispositivo por ID)
@app.route('/devices/<id>', methods=['GET'])
def get_device(id):
    dispositivo = next((d for d in devices if d['id'] == id), None)
    
    # Manejo de error 404 si no existe
    if dispositivo:
        return jsonify(dispositivo), 200
    return jsonify({"error": "Dispositivo no encontrado"}), 404

# 4. PUT /devices/{id} (Actualizar un dispositivo)
@app.route('/devices/<id>', methods=['PUT'])
def update_device(id):
    dispositivo = next((d for d in devices if d['id'] == id), None)
    
    if not dispositivo:
        return jsonify({"error": "Dispositivo no encontrado"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "No se enviaron datos para actualizar"}), 400

    # Actualizar solo los campos enviados, validando que no estén vacíos
    campos_permitidos = ['nombre', 'tipo', 'estado', 'area']
    for campo in campos_permitidos:
        if campo in data:
            if not str(data[campo]).strip():
                 return jsonify({"error": f"El campo '{campo}' no puede estar vacío"}), 400
            dispositivo[campo] = data[campo]

    return jsonify(dispositivo), 200

# 5. DELETE /devices/{id} (Eliminar un dispositivo)
@app.route('/devices/<id>', methods=['DELETE'])
def delete_device(id):
    global devices # Declaramos uso de la variable global
    dispositivo = next((d for d in devices if d['id'] == id), None)
    
    if not dispositivo:
        return jsonify({"error": "Dispositivo no encontrado"}), 404

    devices = [d for d in devices if d['id'] != id]
    return jsonify({"mensaje": "Dispositivo eliminado correctamente"}), 200

# ==========================================
# EJECUCIÓN DEL SERVIDOR
# ==========================================
if __name__ == '__main__':
    # host='0.0.0.0' permite recibir peticiones externas
    app.run(debug=True, host='0.0.0.0', port=5000)
