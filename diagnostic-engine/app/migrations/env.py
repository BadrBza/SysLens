from alembic import context

from app.database.connection import engine, Base
from app.database import models


target_metadata = Base.metadata


with engine.connect() as connection:
    context.configure(
        connection=connection,
        target_metadata=target_metadata
    )

    with context.begin_transaction():
        context.run_migrations()