from sqlalchemy import create_engine, Column, Integer, String, Boolean, DateTime
from sqlalchemy.orm import  sessionmaker, declarative_base

db = create_engine('sqlite:///encomendas.db')
Base = declarative_base()

Session = sessionmaker(bind=db, autocommit=False)
session = Session() 

@event.listens_for(db, "connect")
def eneble_foreign(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


# Cliente: id, nome, email, telemovel
# Produto: id, nome, descricao, preco, stock
# o O stock deve ser sempre iniciado com valor de 100.
# Encomenda: id, data, cliente_id, estado

# o A encomenda poderá estar em 3 estados: Pendente, Em execução e Conclu-
# ída.

# o Uma encomenda deve estar sempre no estado Pendente ao ser criada,
# LinhaEncomenda: id, quantidade, preco_unitario, encomenda_id, produto_id
# ▪ Cada classe deverá possuir:
# o Um construtor __init__().
# o Um método __str__() para apresentar a informação do objeto.
# ▪ Na classe Encomenda, desenvolva um método que crie um ficheiro json com a
# lista de encomendas que encontram-se no estado “Em execução”.

# ▪ Na classe LinhaEncomenda, desenvolva um método que receba o id de uma en-
# comenda e crie um ficheiro de texto com todas as linhas da encomenda.

class Cliente(Base):
    __tablename__ = 'clientes'

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    nome = Column("nome", String(100), nullable=False)
    email = Column("email", String(100), unique=True)
    telemovel = Column("telemovel", String(20), unique=True)

    def __init__(self, nome, email, telemovel):
        self.nome = nome
        self.email = email
        self.telemovel = telemovel
    def __str__(self):
        return f"Cliente(id={self.id}, nome='{self.nome}', email='{self.email}', telemovel='{self.telemovel}')"

class Produto(Base):
    __tablename__ = 'produtos'

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    nome = Column("nome", String(100), nullable=False)
    descricao = Column("descricao", String(255), nullable=False)
    preco = Column("preco", Integer, nullable=False)
    stock = Column("stock", Integer, default=100)

    def __init__(self, nome, descricao, preco):
        self.nome = nome
        self.descricao = descricao
        self.preco = preco
        self.stock = 100


class Encomenda(Base):
    __tablename__ = 'encomendas'

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    data = Column("data", DateTime, nullable=False)
    cliente_id = Column("cliente_id", Integer, nullable=False)
    estado = Column("estado", String(20), default="Pendente")

    def __init__(self, data, cliente_id):
        self.data = data
        self.cliente_id = cliente_id
        self.estado = "Pendente"