#!/usr/bin/env python

from dotenv import load_dotenv
from app import create_app

from app.config.config import Config

load_dotenv()
app = create_app()

if __name__ == '__main__':
    app.run(host=Config.FLASK_HOST, port=Config.FLASK_PORT)
