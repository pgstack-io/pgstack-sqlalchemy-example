"""Accept PgStack context comments."""

from pgstack_sqlalchemy import PgStack

revision = "9a53140f720e"
down_revision = "a925526dcc3b"
branch_labels = None
depends_on = None


def upgrade() -> None:
    PgStack.migration_upgrade()


def downgrade() -> None:
    # The replacement triggers remain compatible with previous application versions.
    pass
