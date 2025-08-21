
import os
from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-0s!imholpma=iofej^cl1a0^!qse@8ox$4qpig8=ci%1s#nd84'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = []

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # Your app
    'troubleshooter_app',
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

ROOT_URLCONF = 'fnfm_troubleshooter.urls'
WSGI_APPLICATION = 'fnfm_troubleshooter.wsgi.application'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],  # optional
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

# The `STATICFILES_DIRS` setting is required for the pyvis graph to be saved
# to a location accessible by the web server.
# This ensures that the code `settings.STATICFILES_DIRS[0]` in views.py
# does not raise an IndexError.
STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'troubleshooter_app', 'static'),
]

# Path to the data folder for your ontology file.
# Note: You need to create a 'data' folder at the root of the project.
DATA_FOLDER = os.path.join(BASE_DIR, 'data')

# Add your Teradata credentials to a .env file in the project root
# and ensure you have python-dotenv installed (`pip install python-dotenv`).
# .env file content should look like:
# TERADATA_USER=your_user
# TERADATA_PASS=your_password
# TERADATA_HOST=your_host



