import requests
import logging
from datetime import datetime, timedelta, timezone

from .models import AllowedPeriods, AppleReviewEntry, AppleReviewRSS

logger = logging.getLogger(__name__)


def parse_date_string(date_str: str):
    try:
        return datetime.strptime(date_str, "%Y-%m-%dT%H:%M:%S%z").replace(tzinfo=timezone.utc)
    except ValueError as e:
        logger.error(f"[parse_date_string] {date_str = }. Error: {e}")
        return None


def calculate_period_threshold(period: AllowedPeriods):
    now = datetime.now(tz=timezone.utc)
    match period:
        case "48h":
            return now - timedelta(hours=48)
        case "7d":
            return now - timedelta(days=7)
        case "30d":
            return now - timedelta(days=30)
        case _:
            return datetime.min


def get_one_page(app_id: str, page_id: int) -> AppleReviewRSS | None:
    try:
        response = requests.get(
            f"https://itunes.apple.com/us/rss/customerreviews/id={app_id}/sortBy=mostRecent/page={page_id}/json"
        )
        if response.status_code == 200:
            feed = response.json()
            feed = AppleReviewRSS(**feed)
            return feed
    except Exception as e:
        logger.error(f"[get_one_page] {app_id = }, {page_id = }. Error: {e}")
    return None


def try_get_review_data(
    app_id: str, cutoff_date: datetime
) -> list[AppleReviewEntry]:
    # Logic is to fetch reviews that are newer than a threshold.
    # So looping over the pages until we find a review that is older than the threshold or we reach the max page limit.

    try:
        logger.info(f"[try_get_review_data] app_id: {app_id}, cutoff_date: {cutoff_date}")
        last_review_date = cutoff_date
        page_id = 1
        max_pages = 10  # Tried 100 and response was "CustomerReviews RSS page depth is limited to 10"
        reviews = []
        while page_id <= max_pages or (
            last_review_date and last_review_date >= cutoff_date
        ):
            feed = get_one_page(app_id, page_id)
            if feed is None or not feed.feed.entry:
                break

            reviews.extend(feed.feed.entry)
            last_review_date = parse_date_string(feed.feed.entry[-1].updated.label)
            page_id = page_id + 1
            print(f"{page_id = }, {last_review_date = } {cutoff_date = }")

        return reviews
    except Exception as e:
        logger.error(
            f"[try_get_review_data] app_id: {app_id}, cutoff_date: {cutoff_date}. Error: {e}"
        )
    return []
