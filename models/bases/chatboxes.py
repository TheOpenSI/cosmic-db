### Core modules ###
from sqlmodel import (
    Field,
    SQLModel
)


### Type hints ###
from uuid import UUID
from sqlalchemy.sql.sqltypes import (
    VARCHAR,
    Text,
    Uuid,
    Boolean
)
from sqlalchemy.dialects.postgresql import JSONB


### Internal modules ###
from ..schemas.chatboxes import ChatHistorySchema


"""
To understand how this file structured, take a look at:
https://fastapi.tiangolo.com/tutorial/sql-databases/#update-the-app-with-multiple-models
"""

class ChatboxBase(SQLModel):
    user_id: UUID = Field(
        nullable=False,
        sa_type=Uuid(
            as_uuid=True,
            native_uuid=True
        ) # pyright: ignore
    )
    name: str = Field(
        max_length=255,
        nullable=False,
        sa_type=Text(
            length=None,
            collation=None
        ) # pyright: ignore
    )
    details: list[ChatHistorySchema] = Field(
        nullable=False,
        sa_type=JSONB(
            none_as_null=True,
            astext_type=None
        ) # pyright: ignore
    )