from fastapi import APIRouter, HTTPException, Query
from app.models.transformer import PaginatedTransformers
from app.services.urja_client import urja_client

router = APIRouter(prefix="/transformers", tags=["Transformers"])

@router.get("", response_model=PaginatedTransformers)
def list_transformers(page: int = Query(1, ge=1)):
    """
    List distribution transformers (DTs).
    """
    try:
        data = urja_client.get_transformers(page=page)
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
