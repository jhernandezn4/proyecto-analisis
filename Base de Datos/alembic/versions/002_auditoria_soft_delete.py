"""Agregar campos de auditoría y soft delete

Revision ID: 002
Revises: 001
Create Date: 2025-10-23

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.sql import func


# revision identifiers, used by Alembic.
revision = '002'
down_revision = '001'
branch_labels = None
depends_on = None


def upgrade() -> None:
    """Agregar campos de auditoría y eliminación lógica."""
    # Agregar fecha_actualizacion
    op.add_column('productos', 
        sa.Column('fecha_actualizacion', 
                  sa.DateTime(timezone=True), 
                  server_default=func.now(),
                  nullable=False)
    )
    
    # Agregar eliminado
    op.add_column('productos', 
        sa.Column('eliminado', 
                  sa.Boolean(), 
                  server_default='false',
                  nullable=False)
    )
    
    # Agregar fecha_eliminacion
    op.add_column('productos', 
        sa.Column('fecha_eliminacion', 
                  sa.DateTime(timezone=True), 
                  nullable=True)
    )
    
    # Crear índice para eliminado (optimiza las consultas que filtran por eliminado=false)
    op.create_index('ix_productos_eliminado', 'productos', ['eliminado'])


def downgrade() -> None:
    """Revertir cambios."""
    op.drop_index('ix_productos_eliminado', table_name='productos')
    op.drop_column('productos', 'fecha_eliminacion')
    op.drop_column('productos', 'eliminado')
    op.drop_column('productos', 'fecha_actualizacion')
