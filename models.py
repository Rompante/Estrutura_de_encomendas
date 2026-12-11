from sqlalchemy import create_engine, event, Column, Integer, String, DateTime,ForeignKey, Float
from sqlalchemy.orm import  sessionmaker, declarative_base
import json

db = create_engine('sqlite:///encomendas.db')
Base = declarative_base()

@event.listens_for(db,"connect")
def enable_foreign_keys(dbapi_connection,connection_record):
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
        return f"nome='{self.nome}', email='{self.email}', telemovel='{self.telemovel}'"

class Produto(Base):
    __tablename__ = 'produtos'

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    produto = Column("produto", String(100), nullable=False)
    descricao = Column("descricao", String(255), nullable=False)
    preco = Column("preco", Float(precision=2), nullable=False)
    stock = Column("stock", Integer, default=100)

    def __init__(self, produto, descricao, preco, stock=100):
        self.produto = produto
        self.descricao = descricao
        self.preco = preco
        self.stock = stock

    def __str__(self):
        return f"produto='{self.produto}', descricao='{self.descricao}', preco={self.preco}, stock={self.stock}"


class Encomenda(Base):
    __tablename__ = 'encomendas'

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    cliente = Column("cliente_id", Integer, nullable=False)
    data = Column("data", DateTime, nullable=False)
    estado = Column("estado", String(20), default="Pendente")

    def __init__(self, data, cliente_id, estado="Pendente"):
        self.data = data
        self.cliente = cliente_id
        self.estado = estado
    # A encomenda poderá estar em 3 estados: Pendente, Em execução e Concluída.
    def __str__(self):
        return f"Encomenda do cliente {self.cliente}, estado='{self.estado}'"

    def json(self):
        return {
            "data_encomenda": self.data_encomenda,
            "cliente": self.cliente,
        }

    @classmethod
    def estado_em_execucao(cls):
        Session = sessionmaker()
        with Session(bind=db) as session:
            sql = session.query(cls).filter(cls.estado == "Em execução")
            lista_encomendas = []
            

class LinhaEncomenda(Base):
    __tablename__ = 'linhas_encomenda'

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    encomenda_id = Column("encomenda_id", ForeignKey("encomendas.id"))
    produto = Column("produto", ForeignKey("produtos.id"))
    preco_unitario = Column("preco_unitario", Float(precision=2), nullable=False)
    qtde = Column("quantidade", Integer)

    def __init__(self, qtde, preco_unitario, encomenda_id, produto):
        self.qtde = qtde
        self.preco_unitario = preco_unitario
        self.encomenda_id = encomenda_id
        self.produto = produto

    def __str__(self):
        return f"quantidade={self.qtde}, preco_unitario={self.preco_unitario}, encomenda_id={self.encomenda_id}, produto_id={self.produto})"