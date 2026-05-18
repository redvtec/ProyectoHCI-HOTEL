from datetime import datetime
from typing import List

class NotificationService:
    _log: List[str] = []

    @classmethod
    def send(cls, user_email: str, message: str):
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        entry = f"[{timestamp}] PARA: {user_email} | MSG: {message}"
        cls._log.append(entry)
        print(f"NOTIFICACIÓN ENVIADA: {entry}")

    @classmethod
    def get_logs(cls) -> List[str]:
        return cls._log
