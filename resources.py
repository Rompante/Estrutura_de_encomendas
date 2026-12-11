from sqlalchemy.orm import sessionmaker
from models import *

Session = sessionmaker()

def register_cliente(c:Cliente):
    session = Session(bind=db)
    clientes = session.query(Cliente).filter(Cliente.email == c.email).first() # Linha ou None

    if clientes:
        raise ValueError(f"Cliente com email {c.email} já existe.")
    session.add(c)
    session.commit()
    print(f"Cliente {c.nome} registado com sucesso.")
    session.close()

def registar_produto (p: Produto):
    with Session(bind=db) as session:
        session.add(p)
        session.commit()
        print(f"Produto registado com sucesso.")

def registar_encomenda(e: Encomenda):
    with Session(bind=db) as session:
        cliente = session.query(Cliente).filter(Cliente.id == e.cliente).first()
        if not cliente:
            raise ValueError(f"não existe cliente com id indicado!.")
        session.add(e)
        session.commit()
        print(f"Encomenda registada com sucesso.")

def registar_linha_encomenda(le: LinhaEncomenda):
    with Session(bind=db) as session:
        encomenda = session.query(Encomenda).filter(Encomenda.id == le.encomenda_id).first()
        if not encomenda:
            raise ValueError(f"Não existe encomenda com id indicado!.")
        produto = session.query(Produto).filter(Produto.id == le.produto).first()
        if not produto:
            raise ValueError(f"Não existe produto com id indicado!.")
        preco_compra = produto.preco
        if le.preco_unit < preco_compra:
            raise ValueError(f"Preço de venda inferior ao preço do produto.")
        session.add(le)
        session.commit()
        print(f"Linha de encomenda registada com sucesso.")