"""Crear tabla productos

Revision ID: 001_inicial
Revises: 
Create Date: 2025-10-23 10:00:00.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '001_inicial'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Crear tabla productos
    op.create_table(
        'productos',
        sa.Column('id', sa.Integer(), autoincrement=True, nullable=False),
        sa.Column('nombre', sa.String(length=255), nullable=False),
        sa.Column('codigo', sa.String(length=50), nullable=False),
        sa.Column('descripcion', sa.String(length=500), nullable=False),
        sa.Column('precio', sa.Float(), nullable=False),
        sa.Column('cantidad_stock', sa.Integer(), nullable=False),
        sa.Column('activo', sa.Boolean(), server_default='true', nullable=False),
        sa.Column('fecha_creacion', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )
    
    # Crear índices
    op.create_index(op.f('ix_productos_id'), 'productos', ['id'], unique=False)
    op.create_index(op.f('ix_productos_nombre'), 'productos', ['nombre'], unique=True)
    op.create_index(op.f('ix_productos_codigo'), 'productos', ['codigo'], unique=True)


def downgrade() -> None:
    # Eliminar índices
    op.drop_index(op.f('ix_productos_codigo'), table_name='productos')
    op.drop_index(op.f('ix_productos_nombre'), table_name='productos')
    op.drop_index(op.f('ix_productos_id'), table_name='productos')
    
    # Eliminar tabla
    op.drop_table('productos')
