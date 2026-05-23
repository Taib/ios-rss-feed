from datetime import datetime, timezone

import requests
import logging

from .models import   AppleReviewRSS

logger = logging.getLogger(__name__)
 
def parse_date_string(date_str: str):
    try:
        datetime.strptime(date_str, "%Y-%m-%dT%H:%M:%S%z").replace(tzinfo=timezone.utc)
    except ValueError as e:
        logger.error(f"Error parsing date string: {date_str}. Error: {e}")
        return None

def try_get_app_info(app_id: str) -> AppleReviewRSS | dict | None:
    # Logic to check if reviews exist for the given app_id
    try:
        logger.info(f"[try_get_app_info] app_id: {app_id}")
        response = requests.get(f"https://itunes.apple.com/us/rss/customerreviews/id={app_id}/sortBy=mostRecent/page=1/json")
        if response.status_code == 200:
            feed = response.json()
            logger.debug(f"[try_get_app_info] Fetched {app_id = }, {feed['feed']['author']['name'] = }, {feed['feed']['id'] = } {feed['feed']['updated'] = }{feed['feed']['entry'][0]["author"] = }")
            feed = AppleReviewRSS(**feed)
            return feed
    except Exception as e:
        logger.error(f"[try_get_app_info] app_id: {app_id}. Error: {e}")
        pass
    return None

