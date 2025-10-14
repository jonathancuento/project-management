from flask_sqlalchemy import SQLAlchemy
from flask_caching import Cache
from flask_marshmallow import Marshmallow

db = SQLAlchemy()
cache = Cache()
ma = Marshmallow()
