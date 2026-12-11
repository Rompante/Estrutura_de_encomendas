"""Ponto de entrada simples para experimentar as funções."""
from datetime import datetime

from functions import (
    alterar_estado_encomenda,
    registar_cliente,
    registar_encomenda,
    registar_linha_encomenda,
    registar_produto,
)
from models import Encomenda, LinhaEncomenda, SessionLocal


def mostrar_menu():
    print("\nGESTÃO DE ENCOMENDAS")
    print("1 - Registar cliente")
    print("2 - Registar produto")
    print("3 - Registar encomenda")
    print("4 - Registar linha de encomenda")
    print("5 - Alterar estado da encomenda")
    print("6 - Exportar encomendas em execução para JSON")
    print("7 - Exportar linhas de uma encomenda para TXT")
    print("0 - Sair")


def executar():
    with SessionLocal() as sessao:
        while True:
            mostrar_menu()
            opcao = input("Opção: ").strip()

            try:
                if opcao == "1":
                    cliente = registar_cliente(
                        sessao,
                        input("Nome: "),
                        input("Email: "),
                        input("Telemóvel: "),
                    )
                    print(cliente)
                elif opcao == "2":
                    produto = registar_produto(
                        sessao,
                        input("Nome: "),
                        input("Descrição: "),
                        float(input("Preço: ")),
                    )
                    print(produto)
                elif opcao == "3":
                    cliente_id = int(input("Id do cliente: "))
                    encomenda = registar_encomenda(
                        sessao, datetime.now(), cliente_id
                    )
                    print(encomenda)
                elif opcao == "4":
                    linha = registar_linha_encomenda(
                        sessao,
                        int(input("Quantidade: ")),
                        float(input("Preço unitário: ")),
                        int(input("Id da encomenda: ")),
                        int(input("Id do produto: ")),
                    )
                    print(linha)
                elif opcao == "5":
                    encomenda_id = int(input("Id da encomenda: "))
                    estado = input(
                        "Novo estado (Pendente, Em execução, Concluída): "
                    )
                    alterar_estado_encomenda(sessao, encomenda_id, estado)
                elif opcao == "6":
                    Encomenda.guardar_em_execucao(sessao)
                    print("Ficheiro encomendas_em_execucao.json criado.")
                elif opcao == "7":
                    encomenda_id = int(input("Id da encomenda: "))
                    LinhaEncomenda.guardar_linhas_da_encomenda(
                        sessao, encomenda_id
                    )
                    print(f"Ficheiro linhas_encomenda_{encomenda_id}.txt criado.")
                elif opcao == "0":
                    break
                else:
                    print("Opção inválida.")
            except (ValueError, TypeError) as erro:
                print(f"Erro: {erro}")


if __name__ == "__main__":
    executar()
