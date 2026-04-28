import requests
import pytest

# Configuración de la URL base de tu API local
BASE_URL = "http://127.0.0.1:5000/notifications"

# Pruebas para el endpoint POST /notifications
def test_post_notification_email_success(): # EXITO
    """Caso 1: Envío exitoso por canal Email"""
    payload = {
        "userId": "123",
        "message": "Probando automatización Email",
        "channel": "email"
    }
    response = requests.post(BASE_URL, json=payload)
    assert response.status_code == 201
    assert response.json()["status"] == "Notificación enviada exitosamente"

def test_post_notification_sms_success(): # EXITO
    """Caso 2: Envío exitoso por canal SMS"""
    payload = {
        "userId": "456",
        "message": "Probando automatización SMS",
        "channel": "sms"
    }
    response = requests.post(BASE_URL, json=payload)
    assert response.status_code == 201

def test_post_notification_invalid_channel(): # ERROR
    """Caso 3: Error esperado al enviar un canal no soportado"""
    payload = {
        "userId": "789",
        "message": "Error de canal",
        "channel": "whatsapp"
    }
    response = requests.post(BASE_URL, json=payload)
    assert response.status_code == 400
    assert "no es soportado" in response.json()["error"]

def test_post_notification_missing_fields(): # ERROR
    """Caso 4: Error esperado por campos faltantes (Validación de tipos/existencia)"""
    payload = {
        "userId": "101",
        # Aqui faltaria el campo message
        "channel": "email"
    }
    response = requests.post(BASE_URL, json=payload)
    assert response.status_code == 400
    assert "es obligatorio" in response.json()["error"]

# pruebas para el endpoint GET /notifications
def test_get_history_not_empty(): # EXITO
    """Caso 5: Verificar que el historial responde correctamente"""
    response = requests.get(f"{BASE_URL}")
    assert response.status_code == 200
    assert isinstance(response.json()["data"], list)