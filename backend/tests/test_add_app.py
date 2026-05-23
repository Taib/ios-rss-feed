import pytest
from sqlmodel import SQLModel, Session, create_engine
from src.apps.service import AppsService
from src.apps.entities import AppEntity
from src.reviews.entities import AppReviewEntity
from src.apps.models import AppleReviewRSS


@pytest.fixture(scope="function")
def test_db():
    # Create an in-memory SQLite database for testing
    engine = create_engine(
        "sqlite:///:memory:", connect_args={"check_same_thread": False}
    )
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session


@pytest.fixture(scope="function")
def apps_service(test_db):
    return AppsService(session=test_db)


@pytest.fixture(scope="function")
def load_test_data():
    import json

    with open("./tests/data/example.json", "r") as f:
        data = json.load(f)
    return data


def test_add_app(apps_service, load_test_data):
    app_id = "123456789"
    feed_data = AppleReviewRSS(**load_test_data)
    response = apps_service.upsert_app(app_id, feed_data)
    assert response == feed_data  # dummy test just to show case.
