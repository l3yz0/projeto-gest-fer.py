"""Configuração central. Todos os segredos vem de variaveis de ambiente"""

import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Classe de configuração central. Todos os segredos vem de variaveis de ambiente"""

    #chave usada para proteger os formulários contra ataques CSRF. Se não for definida, será usada uma chave padrão.
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'you-will-never-guess'

    #URL do banco de dados. Se não for definida, será usado um banco de dados SQLite local.
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///app.db' 
    SQLALCHEMY_TRACK_MODIFICATIONS = False  # Desativa o rastreamento de modificações para economizar memória

    # Mantém a conexão com o banco de dados ativa e recicla conexoes antigas
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True, "pool_recycle": 3600}  

    SESSION_COOKIE_SECURE = os.environ.get("COOKIE_SECURE", "0") == "1"  # use 1 com HTTPS, 0 com HTTP
    SESSION_COOKIE_HTTPONLY = True  # Impede que o cookie de sessão seja acessível via JavaScript
    SESSION_COOKIE_SAMESITE = 'Lax'  # Protege contra ataques CSRF, permitindo cookies apenas em requisições do mesmo site
    SESSION_REFRESH_EACH_REQUEST = True  # Atualiza a expiração do cookie de sessão a cada requisição

    ITEMS_PER_PAGE = os.environ.get('ITEMS_PER_PAGE', 10)  # Número de itens por página para paginação