import os
import ssl

# Enable logging
LOG_LEVEL = "INFO"

# Visual Customizations
APP_NAME = "RUDAR"
APP_ICON = "/static/assets/images/logo.svg"
LOGO_TARGET_PATH = '/'
FAVICONS = [{"href": "/static/assets/images/favicon.svg"}]

# Flask app secret key (update to a secure, random value)
SECRET_KEY = os.environ.get("SUPERSET_SECRET_KEY")

# Database connection string for metadata
superset_meta_host = os.environ.get("SUPERSET_META_HOST")
superset_meta_port = os.environ.get("SUPERSET_META_PORT")
superset_meta_user = os.environ.get("SUPERSET_META_USER")
superset_meta_password = os.environ.get("SUPERSET_META_PASSWORD")
superset_meta_db = os.environ.get('SUPERSET_META_DB')

IS_DB_CONN_INTERNAL = superset_meta_host in ["mysqlapp", "localhost", "127.0.0.1"]
ssl_context = ssl.create_default_context(cafile="/etc/ssl/certs/ca-certificates.crt")
ssl_context.verify_mode = ssl.CERT_NONE if IS_DB_CONN_INTERNAL else ssl.CERT_REQUIRED
ssl_context.check_hostname = not IS_DB_CONN_INTERNAL
connect_args = {"ssl": ssl_context}

if IS_DB_CONN_INTERNAL:
    connect_args = {
        "ssl_mode": "DISABLED",
        **connect_args
    }
else:
    connect_args = {
        "ssl_mode": "VERIFY_CA",
        "ssl_ca": "/etc/ssl/certs/ca-certificates.crt",
        **connect_args
    }
    
SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{superset_meta_user}:{superset_meta_password}@{superset_meta_host}:{superset_meta_port}/{superset_meta_db}"

# Connection pool size for SQLAlchemy
SQLALCHEMY_ENGINE_OPTIONS = {
    "pool_pre_ping": True,
    "pool_recycle": 1800,
    "connect_args": connect_args
}

# CSRF Protection
WTF_CSRF_ENABLED = True
WTF_CSRF_EXEMPT_LIST = []
WTF_CSRF_TIME_LIMIT = None

# Allow user self-registration
AUTH_USER_REGISTRATION = False
AUTH_USER_REGISTRATION_ROLE = "Public"  # Default role for new users

# Custom feature flags
FEATURE_FLAGS = {
    "ALERT_REPORTS": True,
    "DASHBOARD_NATIVE_FILTERS": True,
    "ENABLE_TEMPLATE_PROCESSING": True,
}

# Caching (optional, but recommended for performance)
CACHE_CONFIG = {
    "CACHE_TYPE": "RedisCache",
    "CACHE_DEFAULT_TIMEOUT": 300,
    "CACHE_KEY_PREFIX": "superset_",
    "CACHE_REDIS_HOST": "redisapp",  # Change to Redis hostname if hosted elsewhere
    "CACHE_REDIS_PORT": 6379,
    "CACHE_REDIS_DB": 0,
}

# E-mail configuration for notifications
'''
SMTP_CONFIG = {
    "SMTP_HOST": "smtp.your-email-provider.com",
    "SMTP_STARTTLS": True,
    "SMTP_SSL": False,
    "SMTP_USER": "your-email@domain.com",
    "SMTP_PORT": 587,
    "SMTP_PASSWORD": "your-email-password",
    "MAIL_DEFAULT_SENDER": "Superset <your-email@domain.com>",
}
'''

# Maximum file upload size (in MB)
MAX_UPLOAD_SIZE = 50

# Additional security headers (recommended)
APP_DEFAULT_SECURE_HEADERS = {
    "Content-Security-Policy": "frame-ancestors 'self'",
    "X-Frame-Options": "SAMEORIGIN",
    "X-XSS-Protection": "1; mode=block",
    "X-Content-Type-Options": "nosniff",
    "Strict-Transport-Security": "max-age=31536000; includeSubDomains",
    "Referrer-Policy": "strict-origin-when-cross-origin",
}

# Celery Configuration (Optional for asynchronous tasks)
class CeleryConfig:
    broker_url = "redis://redisapp:6379/0"
    result_backend = "redis://redisapp:6379/0"
    imports = ("superset.sql_lab",)

CELERY_CONFIG = CeleryConfig

# Additional logging configuration (if needed)
ENABLE_TIME_ROTATE = True
LOG_FORMAT = "[%(asctime)s] %(levelname)s in %(module)s: %(message)s"
