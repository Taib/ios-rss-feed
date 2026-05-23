from fastapi import Depends
from sqlmodel import Session, select

import logging

from ..db import get_session
from .models import AppleReviewFeed, AppsListingData
from .entities import AppEntity
from .utils import parse_date_string

logger = logging.getLogger(__name__)


class AppsService:
    def __init__(self, session: Session = Depends(get_session)):
        self.session = session

    def get_all_apps(self) -> list[AppsListingData]:
        results = self.session.exec(
            select(
                AppEntity.id,
                AppEntity.author,
                AppEntity.updated_at,
                AppEntity.title,
            ).order_by(AppEntity.created_at.desc())
        ).all()
        logger.info(f"[get_all_apps] {results = }")
        return [
            AppsListingData(
                id=app_id, author=author, updated_at=updated_at, title=title
            )
            for app_id, author, updated_at, title in results
        ]

    def upsert_app(self, app_id: str, feed_data: AppleReviewFeed):
        # To save or update app data
        logger.debug(f"[upsert_app] app with id {app_id = }")
        update_time = parse_date_string(feed_data.feed.updated.label)
        app = self.get_app_by_id(app_id)
        if not app: 
            app = AppEntity(
                id=app_id,
                author=feed_data.feed.author.name.label,
                title=feed_data.feed.title.label,
                updated_at=update_time,
            )
            self.session.add(app)
        else: 
            app.author = feed_data.feed.author.name.label
            app.title = feed_data.feed.title.label
            app.updated_at = update_time
        self.session.commit()
        return feed_data

    def get_app_by_id(self, app_id: str) -> AppEntity | None:
        app = self.session.get(AppEntity, app_id)
        return app
