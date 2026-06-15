from flask import Blueprint

# Web pages ka blueprint
web_bp = Blueprint('web', __name__)

# Routes import karein
from . import routes