# Gestão de encomendas

Aplicação de consola para gerir clientes, produtos, encomendas e linhas de encomenda com Python, SQLAlchemy, SQLite e Alembic.

## Instalação

```bash
python -m venv venv
```

No Windows, ativa o ambiente com:

```powershell
venv\Scripts\activate
```

No Linux ou macOS:

```bash
source venv/bin/activate
```

Instala as dependências e cria as tabelas através da migração:

```bash
pip install -r requirements.txt
alembic upgrade head
```

Inicia a aplicação:

```bash
python main.py
```

## Organização

- `models.py`: quatro modelos SQLAlchemy e relações entre eles.
- `functions.py`: funções independentes para registar dados, alterar estados e ler/escrever JSON.
- `main.py`: menu de consola.
- `alembic/`: configuração e migração inicial da base de dados.

## Regras aplicadas

- Cada cliente tem um email único.
- O stock inicial de cada produto é 100.
- Uma encomenda começa no estado **Pendente**.
- Os estados aceites são **Pendente**, **Em execução** e **Concluída**.
- Antes de criar uma encomenda ou linha, são verificados os respetivos IDs.
- O preço unitário de uma linha tem de ser superior ao preço atual do produto.
- Ao concluir uma encomenda, a aplicação apresenta o valor total das linhas.
- As encomendas em execução podem ser guardadas em `encomendas_em_execucao.json`; as linhas de uma encomenda podem ser guardadas num ficheiro TXT.

A classe `Encomenda` tem o método `guardar_em_execucao(sessao)`. A classe `LinhaEncomenda` tem o método `guardar_linhas_da_encomenda(sessao, encomenda_id)`.
