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
        Cliente = session.query(Cliente).filter(Cliente.id == e.cliente).first()
        if not Cliente:
            raise ValueError(f"não existe cliente com id indicado!.")
        session.add(e)
        session.commit()
        print(f"Encomenda registada com sucesso.")