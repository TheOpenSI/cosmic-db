"""
Base models required by CoSMIC DB micro-service.


Each base declares only the columns shared by every CoSMIC service and is
inherited by the matching table model in `models/tables/` (`UserBase` ->
`Users`, `RoleBase` -> `Roles`, ...). This style of class naming is
following the multiple-models pattern of the FastAPI SQL databases tutorial.
"""


### Core modules ###


### Type hints ###


### Internal modules ###
from .chatboxes import ChatboxBase
from .configurations import ConfigurationBase
from .emissions import EmissionBase
from .roles import RoleBase
from .services import ServiceBase
from .user_identities import UserIdentityBase
from .users import UserBase


__all__: list[str] = [
    "ChatboxBase",
    "ConfigurationBase",
    "EmissionBase",
    "RoleBase",
    "ServiceBase",
    "UserIdentityBase",
    "UserBase"
]