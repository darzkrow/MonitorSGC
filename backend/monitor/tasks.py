import os
import requests
from celery import shared_task
from .models import MonitorTarget, IncidentLog

# Placeholder para la función de envío a Telegram
def send_telegram_alert(message):
    """
    Envía un mensaje de alerta a un chat de Telegram.
    """
    bot_token = os.getenv('TELEGRAM_BOT_TOKEN')
    chat_id = os.getenv('TELEGRAM_CHAT_ID')
    
    if not bot_token or not chat_id or bot_token == 'YOUR_TELEGRAM_BOT_TOKEN':
        print("Telegram token/chat ID not configured. Skipping notification.")
        return

    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "Markdown"
    }
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error sending Telegram alert: {e}")

@shared_task
def check_service_status():
    """
    Tarea de Celery para verificar el estado de todos los servicios activos.
    """
    active_targets = MonitorTarget.objects.filter(is_active=True)
    
    for target in active_targets:
        try:
            response = requests.get(target.url, timeout=10)
            
            if response.status_code >= 400:
                # Error HTTP (4xx, 5xx)
                message = f"🚨 *Alerta de Servicio* 🚨\n\n*Servicio:* {target.name}\n*URL:* {target.url}\n*Error:* Código de estado {response.status_code}"
                IncidentLog.objects.create(
                    target=target,
                    status_code=response.status_code,
                    error_message=f"HTTP status code: {response.status_code}"
                )
                send_telegram_alert(message)

        except requests.exceptions.Timeout:
            # Error de Timeout
            message = f"🚨 *Alerta de Timeout* 🚨\n\n*Servicio:* {target.name}\n*URL:* {target.url}\n*Error:* La petición ha superado el tiempo de espera."
            IncidentLog.objects.create(
                target=target,
                error_message="Request timed out"
            )
            send_telegram_alert(message)
            
        except requests.exceptions.RequestException as e:
            # Otro tipo de error en la petición
            message = f"🚨 *Alerta de Conexión* 🚨\n\n*Servicio:* {target.name}\n*URL:* {target.url}\n*Error:* {str(e)}"
            IncidentLog.objects.create(
                target=target,
                error_message=str(e)
            )
            send_telegram_alert(message)
