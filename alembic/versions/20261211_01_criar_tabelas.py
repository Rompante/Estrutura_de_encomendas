"""Cria as tabelas de clientes, produtos e encomendas.

Revision ID: 20261211_01
Revises:
Create Date: 2026-12-11
"""
from alembic import op
import sqlalchemy as sa

revision = "20261211_01"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "clientes",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("nome", sa.String(length=100), nullable=False),
        sa.Column("email", sa.String(length=100), nullable=False),
        sa.Column("telemovel", sa.String(length=20), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("email"),
    )
    op.create_table(
        "produtos",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("nome", sa.String(length=100), nullable=False),
        sa.Column("descricao", sa.String(length=255), nullable=False),
        sa.Column("preco", sa.Float(), nullable=False),
        sa.Column("stock", sa.Integer(), nullable=False),
        sa.CheckConstraint("stock >= 0", name="ck_produtos_stock"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_table(
        "encomendas",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("data", sa.DateTime(), nullable=False),
        sa.Column("cliente_id", sa.Integer(), nullable=False),
        sa.Column("estado", sa.String(length=20), nullable=False),
        sa.CheckConstraint(
            "estado IN ('Pendente', 'Em execução', 'Concluída')",
            name="ck_encomendas_estado",
        ),
        sa.ForeignKeyConstraint(["cliente_id"], ["clientes.id"]),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_table(
        "linhas_encomenda",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("quantidade", sa.Integer(), nullable=False),
        sa.Column("preco_unitario", sa.Float(), nullable=False),
        sa.Column("encomenda_id", sa.Integer(), nullable=False),
        sa.Column("produto_id", sa.Integer(), nullable=False),
        sa.CheckConstraint("quantidade > 0", name="ck_linhas_quantidade"),
        sa.ForeignKeyConstraint(["encomenda_id"], ["encomendas.id"]),
        sa.ForeignKeyConstraint(["produto_id"], ["produtos.id"]),
        sa.PrimaryKeyConstraint("id"),
    )


def downgrade():
    op.drop_table("linhas_encomenda")
    op.drop_table("encomendas")
    op.drop_table("produtos")
    op.drop_table("clientes")
