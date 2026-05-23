from datetime import datetime
from sqlmodel import Field, SQLModel, Column, TIMESTAMP, text


class AppEntity(SQLModel, table=True):
    id: str | None = Field(default=None, primary_key=True)
    author: str = Field(index=True)
    title: str = Field()
    created_at: datetime = Field(
        # Copied from
        # https://stackoverflow.com/questions/75350395/how-should-we-manage-datetime-fields-in-sqlmodel-in-python
        sa_column=Column(
            TIMESTAMP(timezone=True),
            nullable=False,
            server_default=text("CURRENT_TIMESTAMP"),
            index=True,
        ),
    )
    updated_at: datetime = Field(
        sa_column=Column(
            TIMESTAMP(timezone=True),
            nullable=False,
            server_default=text("CURRENT_TIMESTAMP"),
            index=True,
        ),
    )
