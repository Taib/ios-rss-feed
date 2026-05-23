from fastapi import APIRouter, Depends, HTTPException
import logging

from .service import AppsService
from .models import AppsListingResponse
from .utils import try_get_app_info

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/apps", tags=["apps"])


@router.get("/", response_model=AppsListingResponse)
async def get_all_apps(service: AppsService = Depends()):
    try:
        return AppsListingResponse(data=service.get_all_apps(), success=True)
    except Exception as e:
        logger.error(f"[get_all_apps] Error: {e}")
        raise HTTPException(
            status_code=500, detail=f"Error occurred while fetching apps: {str(e)}"
        )


@router.post("/{app_id}")
async def upsert_app(app_id: str, service: AppsService = Depends()):
    # Logic to save app data
    try:
        if feed_data := try_get_app_info(app_id):
            return {
                "data": True if service.upsert_app(app_id, feed_data) else False,
                "success": True,
            }
        return {
            "data": None,
            "success": False,
            "message": f"Fetch failed {app_id = }",
        }
    except Exception as e:
        logger.error(f"[upsert_app] {app_id = }: {e = }")
        raise HTTPException(
            status_code=500, detail=f"Error occurred while upserting app: {str(e)}"
        ) from e
