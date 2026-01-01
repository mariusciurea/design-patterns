"""Project settings"""
from pathlib import Path

class Settings:
    BASE_DIR = Path(__file__).parent.resolve()
    DATA_DIR = BASE_DIR / "_input_data"


interface_settings = Settings()