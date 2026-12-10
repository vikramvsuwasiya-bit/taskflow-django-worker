import os
from pathlib import Path
from dotenv import load_dotenv
load_dotenv(Path(__file__).resolve().parent.parent / '.env')
SECRET_KEY = os.environ['DJANGO_SECRET_KEY']
INSTALLED_APPS = ['worker']
USE_TZ = True
TIME_ZONE = 'UTC'
DATABASES = {'default': {'ENGINE': 'django.db.backends.mysql', 'NAME': os.environ['DB_DATABASE'], 'USER': os.environ['DB_USERNAME'], 'PASSWORD': os.environ['DB_PASSWORD'], 'HOST': os.getenv('DB_HOST','127.0.0.1'), 'PORT': os.getenv('DB_PORT','3306')}}
