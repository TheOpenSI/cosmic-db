### Core modules ###
from sqlmodel import (
    Field,
    SQLModel
)


### Type hints ###
from sqlalchemy.sql.sqltypes import (
    VARCHAR,
    Text,
    Boolean
)


### Internal modules ###


"""
To understand how this file structured, take a look at:
https://fastapi.tiangolo.com/tutorial/sql-databases/#update-the-app-with-multiple-models
"""

class ServiceBase(SQLModel):
    name: str = Field(
        max_length=100,
        nullable=False,
        sa_type=VARCHAR(
            length=100,
            collation=None
        ) # pyright: ignore
    )
    desc: str | None = Field(
        default=None,
        nullable=True,
        sa_type=Text(
            length=None,
            collation=None
        ) # pyright: ignore
    )
    status: bool = Field(
        default=True,
        nullable=False,
        sa_type=Boolean(
            create_constraint=False,
            name=None
        ) # pyright: ignore
    )
    memory_capability: bool = Field(
        default=False,
        nullable=False,
        sa_type=Boolean(
            create_constraint=False,
            name=None
        ) # pyright: ignore
    )