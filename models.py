"""Modelos da aplicação de gestão de encomendas."""
import json
from datetime import datetime

from sqlalchemy import (
    CheckConstraint,
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    create_engine,
    event,
)
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

db = create_engine("sqlite:///encomendas.db")
Base = declarative_base()

@event.listens_for(db, "connect")
def ativar_chaves_estrangeiras(conexao, registo):
    cursor = conexao.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()

SessionLocal = sessionmaker(bind=db)


class Cliente(Base):
    __tablename__ = "clientes"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False, unique=True)
    telemovel = Column(String(20), nullable=False)

    encomendas = relationship("Encomenda", back_populates="cliente")

    def __init__(self, nome, email, telemovel):
        self.nome = nome
        self.email = email
        self.telemovel = telemovel

    def __str__(self):
        return (
            f"Cliente {self.id}: {self.nome}, email={self.email}, "
            f"telemóvel={self.telemovel}"
        )


class Produto(Base):
    __tablename__ = "produtos"
    __table_args__ = (CheckConstraint("stock >= 0", name="ck_produtos_stock"),)

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    descricao = Column(String(255), nullable=False)
    preco = Column(Float, nullable=False)
    stock = Column(Integer, nullable=False, default=100)

    linhas_encomenda = relationship("LinhaEncomenda", back_populates="produto")

    def __init__(self, nome, descricao, preco, stock=100):
        self.nome = nome
        self.descricao = descricao
        self.preco = preco
        self.stock = stock

    def __str__(self):
        return (
            f"Produto {self.id}: {self.nome}, preço={self.preco:.2f} €, "
            f"stock={self.stock}"
        )


class Encomenda(Base):
    __tablename__ = "encomendas"
    __table_args__ = (
        CheckConstraint(
            "estado IN ('Pendente', 'Em execução', 'Concluída')",
            name="ck_encomendas_estado",
        ),
    )

    id = Column(Integer, primary_key=True, autoincrement=True)
    data = Column(DateTime, nullable=False, default=datetime.now)
    cliente_id = Column(Integer, ForeignKey("clientes.id"), nullable=False)
    estado = Column(String(20), nullable=False, default="Pendente")

    cliente = relationship("Cliente", back_populates="encomendas")
    linhas = relationship("LinhaEncomenda", back_populates="encomenda")

    def __init__(self, data, cliente_id):
        self.data = data or datetime.now()
        self.cliente_id = cliente_id
        self.estado = "Pendente"

    def __str__(self):
        return (
            f"Encomenda {self.id}: cliente={self.cliente_id}, "
            f"data={self.data}, estado={self.estado}"
        )

    @staticmethod
    def guardar_em_execucao(sessao, nome_ficheiro="encomendas_em_execucao.json"):
        """Guarda num JSON as encomendas que estão em execução."""
        encomendas = (
            sessao.query(Encomenda)
            .filter_by(estado="Em execução")
            .order_by(Encomenda.id)
            .all()
        )
        dados = [
            {
                "id": encomenda.id,
                "data": encomenda.data.isoformat(),
                "cliente_id": encomenda.cliente_id,
                "estado": encomenda.estado,
            }
            for encomenda in encomendas
        ]
        with open(nome_ficheiro, "w", encoding="utf-8") as ficheiro:
            json.dump(dados, ficheiro, ensure_ascii=False, indent=4)
        return dados


class LinhaEncomenda(Base):
    __tablename__ = "linhas_encomenda"
    __table_args__ = (
        CheckConstraint("quantidade > 0", name="ck_linhas_quantidade"),
    )

    id = Column(Integer, primary_key=True, autoincrement=True)
    quantidade = Column(Integer, nullable=False)
    preco_unitario = Column(Float, nullable=False)
    encomenda_id = Column(Integer, ForeignKey("encomendas.id"), nullable=False)
    produto_id = Column(Integer, ForeignKey("produtos.id"), nullable=False)

    encomenda = relationship("Encomenda", back_populates="linhas")
    produto = relationship("Produto", back_populates="linhas_encomenda")

    def __init__(self, quantidade, preco_unitario, encomenda_id, produto_id):
        self.quantidade = quantidade
        self.preco_unitario = preco_unitario
        self.encomenda_id = encomenda_id
        self.produto_id = produto_id

    def __str__(self):
        return (
            f"Linha {self.id}: encomenda={self.encomenda_id}, "
            f"produto={self.produto_id}, quantidade={self.quantidade}, "
            f"preço unitário={self.preco_unitario:.2f} €"
        )

    @staticmethod
    def guardar_linhas_da_encomenda(
        sessao, encomenda_id, nome_ficheiro=None
    ):
        """Escreve num ficheiro de texto todas as linhas de uma encomenda."""
        linhas = (
            sessao.query(LinhaEncomenda)
            .filter_by(encomenda_id=encomenda_id)
            .order_by(LinhaEncomenda.id)
            .all()
        )
        if nome_ficheiro is None:
            nome_ficheiro = f"linhas_encomenda_{encomenda_id}.txt"
        with open(nome_ficheiro, "w", encoding="utf-8") as ficheiro:
            if not linhas:
                ficheiro.write(f"A encomenda {encomenda_id} não tem linhas.\n")
            else:
                for linha in linhas:
                    ficheiro.write(str(linha) + "\n")
        return linhas
