from flask import Flask
from config import Config
# from flask_sqlalchemy import SQLAlchemy
# from sqlalchemy.sql import text
# from flask_migrate import Migrate


app = Flask(__name__)
app.config.from_object(Config)

@app.route('/')
def index():
    return "helloofosds84834"

# app.config.from_object(Config)
#
# db = SQLAlchemy(app)
# app.app_context().push()
# migrate = Migrate(app, db)
#
#
# # results = db.session.execute(text("show databases"))
# # for row in results:
# #     print(row)
#
# from book_library_app import authors
# from book_library_app import models
# from book_library_app import db_manage_commands
#
#
#
# # @app.route("/")
# # def index():
# #     return "True"
#
#
# # in terminal: "set FLASK_APP=book_library.py"