import os
from dotenv import load_dotenv
from pathlib import Path

base_dir = Path(__file__).resolve().parent
env_file = base_dir / '.env'
load_dotenv(env_file)
# plik przechowuje ustawienia aplikacji
class Config:
    DEBUG = True # podczas modyfikacji serwer aut. sie restartuje
    # SECRET_KEY = 'SomeRandomString' #używane przez flask zabezpieczenie danych
    SECRET_KEY = os.environ.get('SECRET_KEY') #używane przez flask zabezpieczenie danych

print(Config.SECRET_KEY)