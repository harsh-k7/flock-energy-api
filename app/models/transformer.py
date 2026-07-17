from pydantic import BaseModel
from typing import Optional, List

class Transformer(BaseModel):
    code: str
    name: Optional[str] = None
    feederCode: Optional[str] = None
    capacityKva: Optional[int] = None

class PaginatedTransformers(BaseModel):
    data: List[Transformer]
    total: int
    page: int
    pageSize: int
