from urllib.parse import quote
from app import Config

def get_rabbit_url(encodeVhost=False):
    ssl_required = (Config.RABBITMQ_HOST != "localhost" and Config.RABBITMQ_HOST != "127.0.0.1" and Config.RABBITMQ_HOST != "rabbitmqapp" and not Config.RABBITMQ_HOST.startswith("192.168."))
    protocol = "amqps" if ssl_required else "amqp"
    vhost = quote(Config.RABBITMQ_VHOST, safe=[]) if encodeVhost else Config.RABBITMQ_VHOST
    return f'{protocol}://{Config.RABBITMQ_USERNAME}:{Config.RABBITMQ_PASSWORD}@{Config.RABBITMQ_HOST}:{Config.RABBITMQ_PORT}/{vhost}'

def get_spring_url():
    protocol = "https" if Config.ENVIRONMENT == 'prod' else "http"
    return f'{protocol}://{Config.SPRING_HOST}:{Config.SPRING_PORT}'

def get_deepseek_url():
    return "https://api.deepseek.com"

def get_openai_url():
    return "https://api.openai.com/v1/"