from flask import Flask, request, jsonify
from abc import ABC, abstractmethod
app = Flask(__name__)

# se implementa el patron de diseño Factory (Factory Pattern) para manejar diferentes proveedores de notificaciones (email, sms, etc.) de manera flexible y escalable.

# Simulacion de una base de datos (en memoria) para guardar las notificaciones
notifications_history = []

# Simulacion de proveedores
class NotificationProvider(ABC):
    @abstractmethod
    def send(self, user_id, message):
        pass

class EmailProvider(NotificationProvider):
    def send(self, user_id, message):
        # Simulacion de envio de email
        print(f"Enviando email a usuario {user_id}: {message}")
        return True

class SMSProvider(NotificationProvider):
    def send(self, user_id, message):
        # Simulacion de envio de SMS
        print(f"Enviando SMS a usuario {user_id}: {message}")
        return True

# segun el channel se selecciona el proveedor adecuado
class NotificationFactory:
    @staticmethod
    def get_provider(channel):
        if channel == "email":
            return EmailProvider()
        elif channel == "sms":
            return SMSProvider()
        else:
            return None
        
# Validacion de entrada
def validate_notification_data(data):
    required_fields = ['userId', 'message', 'channel']

    # Verificar que todos los campos requeridos estén presentes
    for field in required_fields:
        if field not in data:
            return False, f"El campo '{field}' es obligatorio."
    
    if not isinstance(data["userId"], str):
        return False, "El campo 'user_id' debe ser un texto (string)."

    if not isinstance(data["message"], str):
        return False, "El campo 'message' debe ser un texto (string)."

    if data["channel"] not in ["email", "sms"]:
        return False, "El campo 'channel' solo puede ser 'email' o 'sms'."
    
    return True, None
    
# ENDPOINTS
@app.route('/notifications', methods=['POST'])
def send_notification():
    data = request.get_json()

    is_valid, error_message = validate_notification_data(data)

    if not is_valid:
        return jsonify({"error": error_message}), 400 # Bad Request

    user_id = data.get('userId')
    message = data.get('message')
    channel = data.get('channel')

    if not user_id or not message or not channel:
        return jsonify({"error": "Faltan campos requeridos"}), 400 # Bad Request

    try:
        provider = NotificationFactory.get_provider(channel)

        # Si la "fabrica" no devuelve un proveedor valido, se lanza un error
        if not provider:
            raise ValueError(f"El canal '{channel}' no es soportado. Use 'email' o 'sms'.")

        # Intentar envío
        provider.send(user_id, message)

        # Guardar en historial
        notifications_history.append({
            "userId": user_id,
            "message": message,
            "channel": channel
        })
        
        return jsonify({"status": "Notificación enviada exitosamente"}), 201
    except ValueError as e:
        # Captura errores de validación (400 Bad Request)
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        # Captura cualquier otro error inesperado (500 Internal Server Error)
        return jsonify({"error": "Ocurrió un error inesperado en el servidor"}), 500
    
@app.route('/notifications', methods=['GET'])
def get_notifications_history():
    # Devuelve el historial completo de notificaciones
    return jsonify({"data": notifications_history}), 200

if __name__ == '__main__':
    # ejecutar la aplicacion
    app.run(debug=True)
        




