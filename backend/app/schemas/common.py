"""Common schema utilities."""

from pydantic import BaseModel, ConfigDict


class APIModel(BaseModel):
    """Base schema with ORM compatibility enabled."""

    model_config = ConfigDict(from_attributes=True)

