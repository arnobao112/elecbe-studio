"""Tests for ElecBE Studio backend"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from api.main import app
from database.config import get_db
from models.project import Base


@pytest.fixture
def db_session():
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)
    
    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()
    
    app.dependency_overrides[get_db] = override_get_db
    yield
    app.dependency_overrides.clear()


@pytest.fixture
def client(db_session):
    return TestClient(app)


def test_health_check(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_create_project(client):
    response = client.post(
        "/api/projects",
        json={
            "name": "Test Project",
            "address": "123 Test Street",
            "client": "Test Client",
            "building_type": "house",
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test Project"
    assert data["address"] == "123 Test Street"
    assert "id" in data


def test_list_projects(client):
    # Create a project first
    client.post(
        "/api/projects",
        json={"name": "Test Project", "building_type": "house"},
    )
    response = client.get("/api/projects")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1
    assert data[0]["name"] == "Test Project"


def test_get_project(client):
    create_response = client.post(
        "/api/projects",
        json={"name": "Test Project", "building_type": "house"},
    )
    project_id = create_response.json()["id"]
    
    response = client.get(f"/api/projects/{project_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "Test Project"


def test_delete_project(client):
    create_response = client.post(
        "/api/projects",
        json={"name": "Test Project", "building_type": "house"},
    )
    project_id = create_response.json()["id"]
    
    response = client.delete(f"/api/projects/{project_id}")
    assert response.status_code == 200
    
    # Verify deleted
    get_response = client.get(f"/api/projects/{project_id}")
    assert get_response.status_code == 404


def test_create_installation(client):
    # Create project first
    project_response = client.post(
        "/api/projects",
        json={"name": "Test Project", "building_type": "house"},
    )
    project_id = project_response.json()["id"]
    
    response = client.post(
        f"/api/projects/{project_id}/installation",
        json={
            "connection_type": "single_phase_230",
            "network_operator": "Fluvius",
            "earth_connection": "TT",
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["connection_type"] == "single_phase_230"
    assert data["network_operator"] == "Fluvius"


def test_create_panel(client):
    # Create project and installation
    project_response = client.post(
        "/api/projects",
        json={"name": "Test Project", "building_type": "house"},
    )
    project_id = project_response.json()["id"]
    
    installation_response = client.post(
        f"/api/projects/{project_id}/installation",
        json={"connection_type": "single_phase_230"},
    )
    installation_id = installation_response.json()["id"]
    
    response = client.post(
        f"/api/installations/{installation_id}/panels",
        json={
            "name": "Tableau principal",
            "panel_type": "main",
            "rows": 2,
            "modules_per_row": 12,
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Tableau principal"
    assert data["rows"] == 2


def test_calculate_current_single_phase(client):
    response = client.post(
        "/api/calculations/current",
        json={
            "power_watts": 2300,
            "voltage": 230,
            "power_factor": 1.0,
            "phases": 1,
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["result"] == 10.0  # 2300W / 230V = 10A
    assert data["unit"] == "A"
    assert data["is_definitive"] == True


def test_calculate_current_three_phase(client):
    response = client.post(
        "/api/calculations/current",
        json={
            "power_watts": 12000,
            "voltage": 400,
            "power_factor": 1.0,
            "phases": 3,
        },
    )
    assert response.status_code == 200
    data = response.json()
    # 12000 / (sqrt(3) * 400) ≈ 17.32A
    assert abs(data["result"] - 17.32) < 0.1
    assert data["unit"] == "A"


def test_calculate_voltage_drop(client):
    response = client.post(
        "/api/calculations/voltage-drop",
        json={
            "current": 16,
            "length": 20,
            "cross_section": 2.5,
            "voltage": 230,
            "phases": 1,
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert "voltage_drop_percent" in data
    assert "is_acceptable" in data
    # With 16A, 20m, 2.5mm²: drop should be around 4%
    assert data["voltage_drop_percent"] > 0


def test_list_rgie_rules(client):
    response = client.get("/api/rgie/rules")
    assert response.status_code == 200
    data = response.json()
    assert "rules" in data
    assert "total_rules" in data
    assert len(data["rules"]) > 0
    # All placeholder rules should be non_validated
    for rule in data["rules"]:
        assert rule["status"] == "non_validated"


def test_list_symbols(client):
    response = client.get("/api/drawing/symbols")
    assert response.status_code == 200
    data = response.json()
    assert len(data) > 0
    # All symbols should be non-validated
    for symbol in data:
        assert symbol["validated"] == False


def test_generate_single_line(client):
    response = client.post(
        "/api/drawing/single-line",
        json={
            "project_name": "Test Project",
            "panel_name": "Tableau principal",
            "circuits": [
                {"name": "Circuit 1", "usage": "lighting"},
                {"name": "Circuit 2", "usage": "sockets"},
            ],
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert "svg" in data
    assert "<svg" in data["svg"]
