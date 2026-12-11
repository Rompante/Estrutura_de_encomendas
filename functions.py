"""Funções para registar e alterar os dados da aplicação."""
import json

from sqlalchemy.exc import IntegrityError

from models import Cliente, Encomenda, LinhaEncomenda, Produto


def registar_cliente(sessao, nome, email, telemovel):
    """Regista um cliente, sem permitir emails repetidos."""
    if sessao.query(Cliente).filter_by(email=email).first():
        raise ValueError("Já existe um cliente com esse email.")
    cliente = Cliente(nome, email, telemovel)
    sessao.add(cliente)
    try:
        sessao.commit()
    except IntegrityError as erro:
        sessao.rollback()
        raise ValueError("Já existe um cliente com esse email.") from erro
    return cliente


def registar_produto(sessao, nome, descricao, preco):
    """Regista um produto com stock inicial de 100 unidades."""
    if preco < 0:
        raise ValueError("O preço não pode ser negativo.")
    produto = Produto(nome, descricao, preco)
    sessao.add(produto)
    sessao.commit()
    return produto


def registar_encomenda(sessao, data, cliente_id):
    """Regista uma encomenda apenas se o cliente existir."""
    cliente = sessao.get(Cliente, cliente_id)
    if cliente is None:
        raise ValueError("Não existe um cliente com esse id.")
    encomenda = Encomenda(data, cliente_id)
    sessao.add(encomenda)
    sessao.commit()
    return encomenda


def registar_linha_encomenda(
    sessao, quantidade, preco_unitario, encomenda_id, produto_id
):
    """Valida as referências e o preço antes de registar uma linha."""
    encomenda = sessao.get(Encomenda, encomenda_id)
    if encomenda is None:
        raise ValueError("Não existe uma encomenda com esse id.")

    produto = sessao.get(Produto, produto_id)
    if produto is None:
        raise ValueError("Não existe um produto com esse id.")

    if quantidade <= 0:
        raise ValueError("A quantidade tem de ser superior a zero.")
    if preco_unitario <= produto.preco:
        raise ValueError(
            "O preço unitário da linha tem de ser superior ao preço do produto."
        )

    linha = LinhaEncomenda(
        quantidade, preco_unitario, encomenda_id, produto_id
    )
    sessao.add(linha)
    sessao.commit()
    return linha


def alterar_estado_encomenda(sessao, encomenda_id, novo_estado):
    """Altera o estado e mostra o total quando a encomenda fica concluída."""
    estados_validos = ("Pendente", "Em execução", "Concluída")
    if novo_estado not in estados_validos:
        raise ValueError("Estado inválido.")

    encomenda = sessao.get(Encomenda, encomenda_id)
    if encomenda is None:
        raise ValueError("Não existe uma encomenda com esse id.")

    encomenda.estado = novo_estado
    sessao.commit()

    if novo_estado == "Concluída":
        total = sum(
            linha.quantidade * linha.preco_unitario
            for linha in encomenda.linhas
        )
        print(f"Valor total da encomenda {encomenda_id}: {total:.2f} €")
        return total
    return None


def guardar_dados_json(dados, nome_ficheiro):
    """Guarda listas/dicionários num ficheiro JSON."""
    with open(nome_ficheiro, "w", encoding="utf-8") as ficheiro:
        json.dump(dados, ficheiro, ensure_ascii=False, indent=4)


def recuperar_dados_json(nome_ficheiro):
    """Lê e devolve os dados de um ficheiro JSON."""
    with open(nome_ficheiro, "r", encoding="utf-8") as ficheiro:
        return json.load(ficheiro)
