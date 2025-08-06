import os
from dotenv import load_dotenv

load_dotenv()

EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
TO_EMAIL = os.getenv("TO_EMAIL")
CC_EMAILS = os.getenv("CC_EMAILS", "").split(",") if os.getenv("CC_EMAILS") else []
