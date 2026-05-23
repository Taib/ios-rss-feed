from sqlmodel import SQLModel, Field, Column, TIMESTAMP, text
from datetime import datetime

class AppReviewEntity(SQLModel, table=True):
    id: str | None = Field(default=None, primary_key=True)
    app_id: str = Field(index=True)
    author: str
    rating: str
    version: str
    title: str
    content: str
    vote_sum: str
    updated_at: datetime = Field(
        sa_column=Column(
            TIMESTAMP(timezone=True),
            nullable=False,
            # server_default=text("CURRENT_TIMESTAMP"),
            index=True,
        ),
    )
