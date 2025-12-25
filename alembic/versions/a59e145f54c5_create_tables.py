"""create tables

Revision ID: a59e145f54c5
Revises: 3a4f8945abcd
Create Date: 2025-12-25 20:43:07.304025

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a59e145f54c5'
down_revision: Union[str, Sequence[str], None] = '3a4f8945abcd'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
