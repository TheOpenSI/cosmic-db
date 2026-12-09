### Core modules ###
from sqlmodel import (
    Field,
    SQLModel
)


### Type hints ###
from uuid import UUID
from sqlalchemy.sql.sqltypes import (
    VARCHAR,
    Uuid
)


### Internal modules ###



"""
To understand how this file structured, take a look at:
https://fastapi.tiangolo.com/tutorial/sql-databases/#update-the-app-with-multiple-models
"""
class EmissionBase(SQLModel):
    user_id: UUID = Field(
        nullable=False,
        sa_type=Uuid(
            as_uuid=True,
            native_uuid=True
        ) # pyright: ignore
    )
    run_id: UUID = Field(
        nullable=False,
        sa_type=Uuid(
            as_uuid=True,
            native_uuid=True
        ) # pyright: ignore
    )
    duration: float = Field(
        nullable=False
    )
    emissions: float = Field(
        nullable=False
    )
    emissions_rate: float = Field(
        nullable=False
    )
    cpu_power: float = Field(
        nullable=False
    )
    gpu_power: float = Field(
        nullable=False
    )
    ram_power: float = Field(
        nullable=False
    )
    cpu_energy: float = Field(
        nullable=False
    )
    gpu_energy: float = Field(
        nullable=False
    )
    ram_energy: float = Field(
        nullable=False
    )
    energy_consumed: float = Field(
        nullable=False
    )
    water_consumed: float = Field(
        nullable=False
    )
    region: str | None = Field(
        default=None,
        max_length=255,
        nullable=False,
        sa_type=VARCHAR(
            length=255,
            collation=None
        ) # pyright: ignore
    )
    cloud_provider: str | None = Field(
        default=None,
        max_length=255,
        nullable=False,
        sa_type=VARCHAR(
            length=255,
            collation=None
        ) # pyright: ignore
    )
    cloud_region: str | None = Field(
        default=None,
        max_length=255,
        nullable=False,
        sa_type=VARCHAR(
            length=255,
            collation=None
        ) # pyright: ignore
    )
    os: str | None = Field(
        default=None,
        max_length=255,
        nullable=False,
        sa_type=VARCHAR(
            length=255,
            collation=None
        ) # pyright: ignore
    )
    cpu_count: int | None = Field(
        default=None,
        nullable=False
    )
    cpu_model: str | None = Field(
        default=None,
        max_length=255,
        nullable=False,
        sa_type=VARCHAR(
            length=255,
            collation=None
        ) # pyright: ignore
    )
    gpu_count: int | None = Field(
        default=None,
        nullable=False
    )
    gpu_model: str | None = Field(
        default=None,
        max_length=255,
        nullable=False,
        sa_type=VARCHAR(
            length=255,
            collation=None
        ) # pyright: ignore
    )
    longitude: float | None = Field(
        default=None,
        nullable=False
    )
    latitude: float | None = Field(
        default=None,
        nullable=False
    )
    ram_total_size: float | None = Field(
        default=None,
        nullable=False
    )
    tracking_mode: str | None = Field(
        default=None,
        max_length=50,
        nullable=True,
        sa_type=VARCHAR(
            length=50,
            collation=None
        ) # pyright: ignore
    )
    cpu_utilization_percent: float | None = Field(
        default=None,
        nullable=False
    )
    gpu_utilization_percent: float | None = Field(
        default=None,
        nullable=False
    )
    ram_utilization_percent: float | None = Field(
        default=None,
        nullable=False
    )
    ram_used_gb: float | None = Field(
        default=None,
        nullable=False
    )
    on_cloud: str | None = Field(
        default=None,
        max_length=1,
        nullable=False,
        sa_type=VARCHAR(
            length=1,
            collation=None
        ) # pyright: ignore
    )
    pue: float | None = Field(
        default=None,
        nullable=False
    )
    wue: float | None = Field(
        default=None,
        nullable=False
    )