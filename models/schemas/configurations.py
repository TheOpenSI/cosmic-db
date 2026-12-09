### Core modules ###
from pydantic import (
    BaseModel,
    ConfigDict
)


### Type hints ###


### Internal modules ###
from cores.configs import cosmic_db_configs



#==============================================================================#
#       Pydantic validation for incoming requests that modify data in          #
#                   'Configurations' db table JSONB column(s)                  #
#==============================================================================#
class GeneralConfigs(BaseModel):
    """docstring for GeneralConfigs."""
    model_config = ConfigDict(extra="forbid")

    provider:               str         = "ollama"
    model:                  str         = "qwen2.5:7b"
    is_quantised:           bool        = False
    seed:                   int         = 0
    # NOTE:
    # These 2 fields need to be defined and stored from an external mounted
    # volume data that's related to CoSMIC container.
    default_knowledge_path: str         = "/app/data/default/"
    temp_knowledge_path:    str         = "/app/data/temp/"
    # NOTE:
    # This read the specified key's value provided in `cores/cosmic_config.env`
    # file. I don't think this's the right solution to go for but it's the good
    # enough solution for now.
    api_key:                str | None  = cosmic_db_configs.get("OPENAI_API_KEY", None)


class QueryAnalyserConfigs(GeneralConfigs):
    """docstring for QueryAnalyserConfigs."""
    model_config = ConfigDict(extra="forbid")

    # NOTE:
    # On FE, 'Query Analyser' setting will be pre-filled by a default enabled
    # button that apply the same configs from 'General' setting. Unless some
    # special modifications needed (only 'Admin' can do this), this's the
    # default behaviour.
    pass


class ConfigurationSchema(BaseModel):
    """docstring for ConfigurationSchema."""
    model_config = ConfigDict(extra="forbid")

    general:        GeneralConfigs
    query_analyser: QueryAnalyserConfigs


class GeneralConfigsUpdate(BaseModel):
    """docstring for GeneralConfigsUpdate."""
    model_config = ConfigDict(extra="forbid")

    provider:               str | None  = None
    model:                  str | None  = None
    is_quantised:           bool | None = None
    seed:                   int | None  = None
    # NOTE:
    # These 2 fields need to be defined and stored from an external mounted
    # volume data that's related to CoSMIC container.
    default_knowledge_path: str | None  = None
    temp_knowledge_path:    str | None  = None
    # NOTE:
    # This read the specified key's value provided in `cores/cosmic_config.env`
    # file. I don't think this's the right solution to go for but it's the good
    # enough solution for now.
    api_key:                str | None  = None


class QueryAnalyserConfigsUpdate(GeneralConfigsUpdate):
    """docstring for QueryAnalyserConfigsUpdate."""
    model_config = ConfigDict(extra="forbid")

    # NOTE:
    # On FE, 'Query Analyser' setting will be pre-filled by a default enabled
    # button that apply the same configs from 'General' setting. Unless some
    # special modifications needed (only 'Admin' can do this), this's the
    # default behaviour.
    pass


class ConfigurationSchemaUpdate(BaseModel):
    """docstring for ConfigurationSchema."""
    model_config = ConfigDict(extra="forbid")

    general:        GeneralConfigsUpdate | None         = None
    query_analyser: QueryAnalyserConfigsUpdate | None   = None