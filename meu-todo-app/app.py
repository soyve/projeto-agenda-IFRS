from flask import Flask, jsonify, send_from_directory
from models import db

from routes.categorias import categorias_bp
from routes.tarefas import tarefas_bp

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///tarefas.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

app.register_blueprint(categorias_bp)
app.register_blueprint(tarefas_bp)

with app.app_context():
    db.create_all()


@app.route("/")
def index():
    return send_from_directory("static", "index.html")


@app.route("/api")
def api_status():
    return jsonify({"mensagem": "API de tarefas funcionando!"})


if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_ENV") != "production"
    app.run(host="0.0.0.0", port=port, debug=debug)
