from urllib.parse import quote
from app import Config

def get_rabbit_url(encodeVhost=False):
    ssl_required = (Config.RABBITMQ_HOST != "localhost" and Config.RABBITMQ_HOST != "127.0.0.1" and Config.RABBITMQ_HOST != "rabbitmqapp" and not Config.RABBITMQ_HOST.startswith("192.168."))
    protocol = "amqps" if ssl_required else "amqp"
    vhost = quote(Config.RABBITMQ_VHOST, safe=[]) if encodeVhost else Config.RABBITMQ_VHOST
    return f'{protocol}://{Config.RABBITMQ_USERNAME}:{Config.RABBITMQ_PASSWORD}@{Config.RABBITMQ_HOST}:{Config.RABBITMQ_PORT}/{vhost}'

def get_solr_url():
    protocol = "https" if Config.SOLR_PORT == 443 else "http"
    return f'{protocol}://{Config.SOLR_HOST}:{Config.SOLR_PORT}'

def get_tika_url():
    protocol = "https" if Config.TIKA_PORT == 443 else "http"
    return f'{protocol}://{Config.TIKA_HOST}:{Config.TIKA_PORT}'