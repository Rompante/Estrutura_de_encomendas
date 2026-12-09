# Estrutura_de_encomendas

# Criar um ambiente virtual
Codespace
python -m venv nome_ambiente_virtual(venv) 
- python -m venv venv
VS Code
py -m venv nome_ambiente_virtual
# Ativar o ambiente virtual
Codespace
. nome_ambiente_virtual/bin/activate
VS Code
nome_ambiente_virtual/Scripts/activate

# Instalação do SQLAlchemy e do Alembic
pip install sqlalchemy alembic

# Ativar chaves estrangeiras no sqlite
@event.listens_for(db,"connect")
def enable_foreign_keys(dbapi_connection,connection_record):
cursor = dbapi_connection.cursor() cursor.execute("PRAGMA foreign_keys=ON")
cursor.close()

# Inicializar o alembic
alembic init alembic # Cria a pasta alembic e o ficheiro alembic.ini

# Configurar o alembic.ini com a base de dados que vai ficar associada
Configurar o alembic.ini
Linha 89 – Alterar para o caminho da base de dados a ser utilizada no projeto
Configurar env.py

# Por baixo das importações
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),"..")))

# Metadata
from models import Base
target_metadata = Base.metadata

# Criar o ficheiro de migração
alembic revision --autogenerate -m "Mensagem explicativa"

# Migrar para a base de dados
alembic upgrade head