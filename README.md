API Automation Framework - Pytest + Requests
Descripción

Este proyecto implementa un framework de automatización de pruebas para APIs REST utilizando Python 3.11, Pytest y Requests.

El objetivo es validar el correcto funcionamiento de servicios HTTP mediante:

Manejo de verbos HTTP
Autenticación y extracción de tokens
Encadenamiento de servicios
Validación de respuestas
Generación de reportes
Estructura del Proyecto

Instalación
Clonar el repositorio
Crear entorno virtual:
python -m venv env
source env/bin/activate  # Linux/Mac
env\Scripts\activate     # Windows
Instalar dependencias:
pip install -r requirements.txt
Configuración

Crear archivo .env con las credenciales necesarias:

BASE_URL=https://api.ejemplo.com
LLAVE_PUBLICA=xxxxxxxx
LLAVE_PRIVADA=xxxxxxxx
Ejecución de pruebas

Ejecutar todos los tests:

pytest
Flujo de pruebas
Se obtiene un token mediante el servicio de autenticación
Se crea una transacción
Se extrae el ticketNumber de la respuesta
Se realiza la anulación usando el ticket
Reportes
Reporte CSV personalizado

Se genera automáticamente en:

/reports/transactions_report.csv

Incluye:

Fecha y hora
Nombre del test
Estado (SUCCESS / FAILED)
ticketNumber
Código de respuesta
Body de la respuesta
Reporte HTML

Ejecutar:

pytest --html=report.html

Genera un reporte visual con el resultado de las pruebas.

Externalización de configuración (.env)
Tecnologías utilizadas
Python 3.11
Pytest
Requests
JSON
CSV
