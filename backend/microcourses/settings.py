
import os
from pathlib import Path
from dotenv import load_dotenv
load_dotenv(dotenv_path=os.path.join(Path(__file__).resolve().parent.parent, '.env'))
BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = os.getenv('DJANGO_SECRET', os.getenv('JWT_SECRET', 'dev-secret'))
DEBUG = os.getenv('DEBUG', '1') == '1'
ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'rest_framework',
    'rest_framework.authtoken',
    'channels',

    'users',
    'courses',
    'transcripts',
    'websocket_app',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'microcourses.urls'
ASGI_APPLICATION = 'microcourses.asgi.application'

TEMPLATES = [
    { 'BACKEND': 'django.template.backends.django.DjangoTemplates',
      'DIRS': [],
      'APP_DIRS': True,
      'OPTIONS': {'context_processors': [
          'django.template.context_processors.debug',
          'django.template.context_processors.request',
          'django.contrib.auth.context_processors.auth',
          'django.contrib.messages.context_processors.messages',],},},
]

WSGI_APPLICATION = 'microcourses.wsgi.application'

# DATABASE - Djongo (MongoDB)
MONGODB_URI = os.getenv('MONGODB_URI')
if not MONGODB_URI:
    # default local development mongo
    MONGODB_URI = 'mongodb://localhost:27017/microcourses_db'

DATABASES = {
    'default': {
        'ENGINE': 'djongo',
        'CLIENT': {'host': MONGODB_URI}
    }
}

AUTH_PASSWORD_VALIDATORS = []
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True
STATIC_URL = '/static/'
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# REST Framework + JWT settings (SimpleJWT)
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ),
}

from datetime import timedelta
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(days=7),
    'SIGNING_KEY': os.getenv('JWT_SECRET', 'change-me'),
}

# Channels - in-memory for dev
CHANNEL_LAYERS = {
    "default": {"BACKEND":"channels.layers.InMemoryChannelLayer"}
}
AUTH_USER_MODEL = 'users.User'
