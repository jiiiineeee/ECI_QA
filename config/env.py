import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
HEADERS = {
    "Authorization": os.getenv("ACCESS_TOKEN"),
    "Content-Type": "application/json"
}