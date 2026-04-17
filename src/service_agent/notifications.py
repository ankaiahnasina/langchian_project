import requests

SLACK_WEBHOOK_URL = "YOUR_SLACK_WEBHOOK"


def send_critical_notification(message: str) -> None:
    response = requests.post(
        SLACK_WEBHOOK_URL,
        json={"text": message},
        timeout=15,
    )
    response.raise_for_status()
