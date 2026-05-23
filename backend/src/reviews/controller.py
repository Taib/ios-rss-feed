from fastapi import APIRouter, Depends, HTTPException
import logging

from .service import AppReviewsService
from .models import AppReviewsResponse, AllowedPeriods

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/app_reviews", tags=["app_reviews"])


@router.get("/{app_id}/reviews", response_model=AppReviewsResponse)
async def get_reviews_for_app(
    app_id: str,
    period: AllowedPeriods = "48h",
    refresh: bool = True,
    service: AppReviewsService = Depends(),
):
    reviews = service.get_reviews_for_app(app_id, period, auto_refresh=refresh)
    if reviews is not None:
        return AppReviewsResponse(data=reviews, success=True)
    raise HTTPException(
        status_code=404, detail="App not found or no reviews available."
    )
