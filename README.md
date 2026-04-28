# Prueba-Tecnica-QA-Judith-Avalos

Este repositorio contiene la resolución de la prueba técnica para el cargo de QA Entry Level. El proyecto está dividido en tres secciones que abarcan lógica de programación, desarrollo de API con POO y aseguramiento de calidad (QA).

## Tecnologías
* **Lenguaje:** Python 3.14
* **Framework Web:** Flask (Backend)
* **Testing:** Pytest y Requests (Automatización)
* **Herramientas de apoyo:** Thunder Client / cURL

## 📁 Estructura del Proyecto
* `/parte1_logica`: Script con algoritmo de ordenamiento y limpieza de duplicados (sin funciones nativas).
* `/parte2_backend`: API REST para gestión de notificaciones implementada con Patrón Factory.
* `/parte3_qa`: Casos de prueba documentados y scripts de automatización.

---

## Ejecutar el Proyecto

### 1. Requisitos Previos
Es recomendable utilizar un entorno virtual:
```bash
python -m venv env
source env/Scripts/activate  # En Windows: .\env\Scripts\activate
pip install flask pytest requests