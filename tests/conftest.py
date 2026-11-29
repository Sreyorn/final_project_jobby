import pytest
from fastapi.testclient import TestClient
# from app.archived_task_management.main import app 
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.repository.database import get_db
from app.repository.schemas import Base 

#  for testing
TEST_DB_URL = "postgresql+psycopg2://sreyorn@localhost/jobtracker_test"
test_engine = create_engine(TEST_DB_URL)
TestingSessionalLocal = sessionmaker(bind=test_engine)

# creat an application to test 
@pytest.fixture
def test_application(client):
    test_app={
     "company": "Redi",
          "role": "Engineer",
          "location": "Remote",
          "status": "applied"
     }
    res = client.post("/applications",json=test_app)
    return res.json()

@pytest.fixture
def test_db():
    Base.metadata.create_all(bind=test_engine)
    db = TestingSessionalLocal() 
    try:
        yield db 
    finally:
        db.close() 
        Base.metadata.drop_all(bind=test_engine)
@pytest.fixture
def client(test_db):
    def override_get_db():
        try:
            yield test_db
        finally:
            pass
    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app) 
    app.dependency_overrides.clear()

