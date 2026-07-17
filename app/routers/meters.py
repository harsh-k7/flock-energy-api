from fastapi import APIRouter, HTTPException, Query
from app.models.meter import PaginatedMeters, MeterDetail
from app.services.urja_client import urja_client

router = APIRouter(prefix="/meters", tags=["Meters"])

@router.get("", response_model=PaginatedMeters)
def list_meters(q: str = Query("", description="Search by meter number or serial"), page: int = Query(1, ge=1)):
    """
    List meters, optionally filtered by search query.
    """
    try:
        data = urja_client.get_meters(query=q, page=page)
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{meter_id}", response_model=MeterDetail)
def get_meter(meter_id: str):
    """
    Get detailed parameters for a specific meter.
    """
    try:
        data = urja_client.get_meter_detail(meter_id)
        if not data:
            raise HTTPException(status_code=404, detail="Meter not found")
        return data
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
