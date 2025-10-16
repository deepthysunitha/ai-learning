# schemas.py
from pydantic import BaseModel, Field, field_validator
from typing import List, Optional
import re

class EntityData(BaseModel):
    """Schema for a single extracted entity."""
    entity_name: str = Field(description="The primary name of the entity.")
    entity_type: str = Field(description="The type of the entity (e.g., LLC, Corporation, LLP, etc.)")
    entity_state: str = Field(description="The registered state using 2-letter code.")
    formation_date: Optional[str] = Field(None, description="Legal formation date in MM/DD/YYYY.")
    file_number: Optional[str] = Field(default=None, description="The unique stage assigned ID or entity number, if available.")
    ein: Optional[str] = Field(default=None, description="The Employer Identification Number of the entity, if available.")

    @field_validator('formation_date', mode='before')
    @classmethod
    def validate_date_format(cls, value):
        if value is None:
            return value
        # Regex for MM/DD/YY format
        if not re.match(r'^\d{2}/\d{2}/\d{4}$', value):
            raise ValueError('Formation date must be in MM/DD/YYYY format.')
        return value

    @field_validator('entity_state', mode='before')
    @classmethod
    def validate_state_code(cls, value):
        if not re.match(r'^[A-Z]{2}$', value):
            raise ValueError('State must be a 2-letter uppercase code.')
        return value.upper()
