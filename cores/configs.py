### Core modules ###
from dotenv import dotenv_values
from datetime import (
    datetime,
    timezone
)
from pathlib import Path


### Type hints ###
from typing import Any


### Internal modules ###


def get_db_env() -> dict[str, str | None]:
    env_file: Path = Path(__file__).resolve(strict=True).parent.joinpath(
        "cosmic_cfg.env"
    )

    return dotenv_values(
        dotenv_path=env_file,
        encoding= "utf-8"
    )


cosmic_db_configs: dict[str, str | None] = get_db_env()


### Auth BFF IAM management API ###
# Used by users or roles API endpoints to push IAM mutations before writing it
# back to our own db for safe fallback
COSMIC_AUTH_URL: str | None = cosmic_db_configs.get(
    "COSMIC_AUTH_URL",
    "http://cosmic-keycloak-fastapi:8081"
)


### Roles ###
USER_ROLE: str = 'user'
LLM_ROLE: str = 'assistant'
SYSTEM_ROLES: tuple[str, ...] = (
    "admin",
    "user"
)


### OpenAPI extra responses ###
OPENAPI_GET_EXTRA_RESPONSES: dict[int | str, dict[str, Any]] = {
    404: {
        "description": "Requested Data Not Found",
        "content": {
            "application/json": {
                "example": {
                    "detail": {
                        "status": "404 - Not Found",
                        "message": "string"
                    }
                }
            }
        }
    }
}


OPENAPI_POST_EXTRA_RESPONSES: dict[int | str, dict[str, Any]] = {
    400: {
        "description": "Invalid Payload Received",
        "content": {
            "application/json": {
                "example": {
                    "detail": {
                        "status": "400 - Bad Request",
                        "message": "string"
                    }
                }
            }
        }
    },
    409: {
        "description": "Foreign Key Integrity Constraint Error / Matching Data Found",
        "content": {
            "application/json": {
                "example": {
                    "detail": {
                        "status": "409 - Conflict",
                        "message": "string"
                    }
                }
            }
        }
    }
}


OPENAPI_PATCH_EXTRA_RESPONSES: dict[int | str, dict[str, Any]] = {
    **OPENAPI_GET_EXTRA_RESPONSES,
    **OPENAPI_POST_EXTRA_RESPONSES,
    403: {
        "description": "Immutable Fields Modification Denied",
        "content": {
            "application/json": {
                "example": {
                    "detail": {
                        "status": "403 - Forbidden",
                        "message": "string"
                    }
                }
            }
        }
    }
}


OPENAPI_DELETE_EXTRA_RESPONSES: dict[int | str, dict[str, Any]] = {
    **OPENAPI_GET_EXTRA_RESPONSES,
    403: {
        "description": "Delete Active Or Default Core Service Denied",
        "content": {
            "application/json": {
                "example": {
                    "detail": {
                        "status": "403 - Forbidden",
                        "message": "string"
                    }
                }
            }
        }
    }
}


### Dashboard helpers ###
MONTH_LABELS: list[str] = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
]


def shift_month(year: int, month: int, offset: int) -> tuple[int, int]:
    """Return (year, month) with month in 1-12 after applying offset."""
    index = (year * 12 + (month - 1)) + offset
    return index // 12, (index % 12) + 1


def get_rolling_year_months(months: int) -> list[tuple[int, int]]:
    now = datetime.now(tz=timezone.utc)
    current_year = now.year
    current_month = now.month

    return [
        shift_month(current_year, current_month, offset - (months - 1))
        for offset in range(months)
    ]