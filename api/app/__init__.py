from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from config import Config

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    CORS(app, resources={r"/*": {"origins": "http://localhost:5173"}})

    db.init_app(app)

    from app.routes.auth_routes import auth_bp
    from app.routes.salas_route import salas_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(salas_bp)

##rotas de teste
    @app.route('/test')
    def test_page():
        return render_template('test_api.html')
        
    with app.app_context():
        db.create_all()

    return app
