import uuid

BASE_URL = "https://qa-desk.education-services.ru/"
DEFAULT_PASSWORD = "Qwerty123"
WAIT_TIMEOUT = 10


def generate_email():
    return f"user_{uuid.uuid4().hex[:12]}@example.com"


def generate_listing_name():
    return f"Объявление {uuid.uuid4().hex[:8]}"
