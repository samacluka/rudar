from flask import Blueprint
from .report_routes import report_bp
from .prompt_routes import prompt_bp

def register_routes(app):
    app.register_blueprint(report_bp)
    app.register_blueprint(prompt_bp)
