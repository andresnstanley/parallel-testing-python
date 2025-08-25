import os
from dotenv import load_dotenv

load_dotenv()

class Config:

    APP_URL = os.getenv('APP_URL')
    BROWSER = os.getenv('BROWSER', 'chromium').lower()
    HEADLESS = os.getenv('HEADLESS', 'false').lower() == 'true'