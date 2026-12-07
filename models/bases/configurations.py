### Core modules ###
from sqlmodel import (
    Field,
    SQLModel
)


### Type hints ###
from sqlalchemy.sql.sqltypes import Text
from sqlalchemy.dialects.postgresql import JSONB


### Internal modules ###
from ..schemas.configurations import ConfigurationSchema


"""
To understand how this file structured, take a look at:
https://fastapi.tiangolo.com/tutorial/sql-databases/#update-the-app-with-multiple-models
"""

class ConfigurationBase(SQLModel):
    name: str | None = Field(
        default=None,
        nullable=True,
        sa_type=Text(
            length=None,
            collation=None
        ) # pyright: ignore
    )
    details: ConfigurationSchema = Field(
        nullable=False,
        sa_type=JSONB(
            none_as_null=True,
            astext_type=None
        ) # pyright: ignore
    )