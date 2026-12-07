import os
from datetime import timedelta

class Config:
    ENV = os.environ.get('SERVICEFLOW_ENV', os.environ.get('FLASK_ENV', 'development')).lower()
    SECRET_KEY = os.environ.get('SESSION_SECRET') or os.environ.get('SECRET_KEY')
    if not SECRET_KEY and ENV != 'production':
        SECRET_KEY = 'serviceflow-local-development-only'
    if ENV == 'production' and not SECRET_KEY:
        raise RuntimeError('SESSION_SECRET deve ser definida em produção.')
    _database_url = os.environ.get('DATABASE_URL') or 'sqlite:///serviceflow_dev.sqlite3'
    if _database_url.startswith('mysql://'):
        _database_url = _database_url.replace('mysql://', 'mysql+pymysql://', 1)
    SQLALCHEMY_DATABASE_URI = _database_url
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    PERMANENT_SESSION_LIFETIME = timedelta(hours=8)
    SESSION_COOKIE_HTTPONLY = True
    _session_cookie_samesite = os.environ.get('SESSION_COOKIE_SAMESITE', 'Lax').strip()
    if _session_cookie_samesite not in {'Lax', 'Strict', 'None'}:
        raise RuntimeError('SESSION_COOKIE_SAMESITE deve ser Lax, Strict ou None.')
    SESSION_COOKIE_SAMESITE = _session_cookie_samesite
    SESSION_COOKIE_SECURE = os.environ.get('SESSION_COOKIE_SECURE', 'false').lower() == 'true'
    if ENV == 'production' and not SESSION_COOKIE_SECURE:
        raise RuntimeError('SESSION_COOKIE_SECURE=true deve ser definida em produção.')
    SESSION_COOKIE_NAME = 'serviceflow_session'
    MAX_CONTENT_LENGTH = 2 * 1024 * 1024
    RATELIMIT_STORAGE_URI = os.environ.get('RATELIMIT_STORAGE_URI', 'memory://')
    RATELIMIT_HEADERS_ENABLED = True

    JSON_SORT_KEYS = False

    PROFILE_UPLOAD_FOLDER = 'uploads/profiles'
    PROFILE_ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp', 'gif'}
