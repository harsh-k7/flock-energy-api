from pydantic import BaseModel
from typing import Optional, List, Dict, Any

class Meter(BaseModel):
    meterId: str
    serialNo: Optional[str] = None
    make: Optional[str] = None
    phaseType: Optional[str] = None
    installStatus: Optional[str] = None
    dtCode: Optional[str] = None

class PaginatedMeters(BaseModel):
    data: List[Meter]
    total: int
    page: int
    pageSize: int

class MeterDetail(BaseModel):
    meterId: str
    parameters: Dict[str, Any]
