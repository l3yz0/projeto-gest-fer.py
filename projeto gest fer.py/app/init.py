"""Application Factory: monta uma aplicação e registra extenções de rota."""
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect


from config import Config

db = SQLAlchemy()
csrf = CSRFProtect() #Protege todos os formularios POST contra CSRF

def create_app(config_object=Config):
    app = Flask(__name__)
    app.config.from_object(config_object)

    db.init_app(app)
    csrf.init_app(app)

    from .routes import bp
    app.register_blueprint(bp)

    with app.app_context():
        db.create_all()  # Cria todas as tabelas do banco de dados, se ainda não existirem

    @app.after_request
    def cabecalhos_de_seguranca(resp):
        """Adiciona cabeçalhos de segurança a todas as respostas HTTP."""
        resp.headers['X-Content-Type-Options'] = 'nosniff'  # Evita que o navegador faça "sniffing" do tipo de conteúdo
        resp.headers['X-Frame-Options'] = 'SAMEORIGIN'  # Evita que a página seja carregada em iframes de outros domínios
        resp.headers['X-XSS-Protection'] = '1; mode=block'  # Ativa a proteção contra XSS no navegador
        return resp


    return app