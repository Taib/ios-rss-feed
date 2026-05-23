from datetime import datetime

from pydantic import BaseModel


class AppsListingData(BaseModel):
    id: str
    author: str
    title: str | None = None
    updated_at: datetime


class AppsListingResponse(BaseModel):
    data: list[AppsListingData]
    success: bool


class AppleReviewBaseObject(BaseModel):
    label: str


class AppleReviewAuthor(BaseModel):
    name: AppleReviewBaseObject
    uri: AppleReviewBaseObject | None = None
    label: str | None = None


class AppleReviewFeed(BaseModel):
    author: AppleReviewAuthor
    updated: AppleReviewBaseObject
    id: AppleReviewBaseObject
    title: AppleReviewBaseObject


class AppleReviewRSS(BaseModel):
    feed: AppleReviewFeed
