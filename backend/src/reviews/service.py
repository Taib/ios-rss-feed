from fastapi import Depends
from sqlmodel import Session, select
import logging

from ..db import get_session
from .entities import AppReviewEntity
from .models import AllowedPeriods, AppleReviewEntry, AppSimplifiedReview
from .utils import parse_date_string, calculate_period_threshold, try_get_review_data

logger = logging.getLogger(__name__)


class AppReviewsService:
    def __init__(self, session: Session = Depends(get_session)):
        self.session = session

    def get_review_by_id(self, review_id: str) -> AppReviewEntity | None:
        review = self.session.get(AppReviewEntity, review_id)
        return review

    def add_reviews(self, app_id: str, reviews_data: list[AppleReviewEntry]):
        # To save or update app data
        logger.info(f"[add_reviews] app with id {app_id = } ")
        try:  # Naive loop add ;)
            for review in reviews_data:
                if not self.get_review_by_id(review.id.label):
                    self.session.add(
                        AppReviewEntity(
                            id=review.id.label,
                            app_id=app_id,
                            author=review.author.name.label,
                            content=review.content.label,
                            rating=review.rating.label,
                            version=review.version.label,
                            title=review.title.label,
                            vote_sum=review.voteSum.label,
                            updated_at=parse_date_string(review.updated.label),
                        )
                    ) 
            self.session.commit()
        except Exception as e:
            logger.error(f"[add_reviews] app_id: {app_id}. Error: {e}")
        return True

    def get_reviews_for_app(
        self, app_id: str, period: AllowedPeriods, auto_refresh: bool = True
    ) -> list[AppSimplifiedReview] | None:
        cutoff_date = calculate_period_threshold(period)

        reviews = self.session.exec(
            select(AppReviewEntity).where(
                AppReviewEntity.app_id == app_id,
                AppReviewEntity.updated_at >= cutoff_date,
            )
        ).all()

        if auto_refresh:
            latest = reviews[0].updated_at if reviews else cutoff_date
            # oldest = reviews[-1].updated_at if reviews else None
            fresh_reviews = try_get_review_data(app_id, latest)
            fresh_reviews = list(filter(
                lambda r: r.id.label not in [rev.id for rev in reviews], fresh_reviews
            ))
            self.add_reviews(app_id, fresh_reviews)
            return self.get_reviews_for_app(app_id, period, auto_refresh=False)

        return [
            AppSimplifiedReview(
                id=review.id,
                app_id=review.app_id,
                author=review.author,
                content=review.content,
                rating=review.rating,
                version=review.version,
                title=review.title,
                vote_sum=review.vote_sum,
                updated=review.updated_at,
            )
            for review in (reviews or [])
        ]
