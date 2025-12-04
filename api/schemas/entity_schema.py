from pydantic import BaseModel
from typing import Optional

class EntityOut(BaseModel):
    text: str
    canonical: Optional[str]
    label: Optional[str]
    confidence: Optional[float]
