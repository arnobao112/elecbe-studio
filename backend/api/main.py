"""ElecBE Studio - FastAPI application"""
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Dict, Optional
from pydantic import BaseModel
from datetime import datetime
import uuid

from .database import get_db, init_db
from .models.project import (
    Project, Installation, Supply, ElectricalPanel, Differential,
    Circuit, Protection, Cable, Equipment, ElectricalPoint
)
from .electrical_engine import ElectricalEngine, ConnectionType
from .rgie_engine import RGIEEngine, CheckResult
from .drawing_engine import DrawingEngine

app = FastAPI(
    title="ElecBE Studio API",
    description="Backend API for ElecBE Studio - Belgian residential electrical design",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup():
    init_db()


# ============ PYDANTIC SCHEMAS ============

class ProjectCreate(BaseModel):
    name: str
    address: Optional[str] = None
    client: Optional[str] = None
    installer: Optional[str] = None
    building_type: Optional[str] = None
    year: Optional[int] = None
    is_renovation: bool = False


class ProjectResponse(BaseModel):
    id: str
    name: str
    address: Optional[str]
    client: Optional[str]
    installer: Optional[str]
    building_type: Optional[str]
    year: Optional[int]
    is_renovation: bool
    created_at: str
    updated_at: str


class InstallationCreate(BaseModel):
    connection_type: str
    network_operator: Optional[str] = None
    earth_connection: Optional[str] = "TT"


class PanelCreate(BaseModel):
    name: str
    panel_type: str = "main"
    location: Optional[str] = None
    rows: int = 1
    modules_per_row: int = 12


class CircuitCreate(BaseModel):
    name: str
    usage: str
    location: Optional[str] = None
    differential_id: Optional[str] = None
    phases: str = "L"


class CalculationRequest(BaseModel):
    power_watts: float
    voltage: float = 230
    power_factor: float = 1.0
    phases: int = 1


class VoltageDropRequest(BaseModel):
    current: float
    length: float
    cross_section: float
    voltage: float = 230
    phases: int = 1


# ============ PROJECT ENDPOINTS ============

@app.post("/api/projects", response_model=ProjectResponse)
def create_project(project: ProjectCreate, db: Session = Depends(get_db)):
    db_project = Project(
        id=str(uuid.uuid4()),
        name=project.name,
        address=project.address,
        client=project.client,
        installer=project.installer,
        building_type=project.building_type,
        year=project.year,
        is_renovation=project.is_renovation,
    )
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return {
        "id": db_project.id,
        "name": db_project.name,
        "address": db_project.address,
        "client": db_project.client,
        "installer": db_project.installer,
        "building_type": db_project.building_type,
        "year": db_project.year,
        "is_renovation": db_project.is_renovation,
        "created_at": db_project.created_at.isoformat(),
        "updated_at": db_project.updated_at.isoformat(),
    }


@app.get("/api/projects", response_model=List[ProjectResponse])
def list_projects(db: Session = Depends(get_db)):
    projects = db.query(Project).all()
    return [
        {
            "id": p.id,
            "name": p.name,
            "address": p.address,
            "client": p.client,
            "installer": p.installer,
            "building_type": p.building_type,
            "year": p.year,
            "is_renovation": p.is_renovation,
            "created_at": p.created_at.isoformat(),
            "updated_at": p.updated_at.isoformat(),
        }
        for p in projects
    ]


@app.get("/api/projects/{project_id}", response_model=ProjectResponse)
def get_project(project_id: str, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return {
        "id": project.id,
        "name": project.name,
        "address": project.address,
        "client": project.client,
        "installer": project.installer,
        "building_type": project.building_type,
        "year": project.year,
        "is_renovation": project.is_renovation,
        "created_at": project.created_at.isoformat(),
        "updated_at": project.updated_at.isoformat(),
    }


@app.delete("/api/projects/{project_id}")
def delete_project(project_id: str, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    db.delete(project)
    db.commit()
    return {"message": "Project deleted"}


# ============ INSTALLATION ENDPOINTS ============

@app.post("/api/projects/{project_id}/installation")
def create_installation(project_id: str, data: InstallationCreate, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    installation = Installation(
        id=str(uuid.uuid4()),
        project_id=project_id,
        connection_type=data.connection_type,
        network_operator=data.network_operator,
        earth_connection=data.earth_connection,
    )
    db.add(installation)
    db.commit()
    db.refresh(installation)
    return installation.to_dict()


# ============ PANEL ENDPOINTS ============

@app.post("/api/installations/{installation_id}/panels")
def create_panel(installation_id: str, data: PanelCreate, db: Session = Depends(get_db)):
    panel = ElectricalPanel(
        id=str(uuid.uuid4()),
        installation_id=installation_id,
        name=data.name,
        panel_type=data.panel_type,
        location=data.location,
        rows=data.rows,
        modules_per_row=data.modules_per_row,
    )
    db.add(panel)
    db.commit()
    db.refresh(panel)
    return panel.to_dict()


@app.get("/api/installations/{installation_id}/panels")
def list_panels(installation_id: str, db: Session = Depends(get_db)):
    panels = db.query(ElectricalPanel).filter(ElectricalPanel.installation_id == installation_id).all()
    return [p.to_dict() for p in panels]


# ============ CIRCUIT ENDPOINTS ============

@app.post("/api/panels/{panel_id}/circuits")
def create_circuit(panel_id: str, data: CircuitCreate, db: Session = Depends(get_db)):
    panel = db.query(ElectricalPanel).filter(ElectricalPanel.id == panel_id).first()
    if not panel:
        raise HTTPException(status_code=404, detail="Panel not found")
    
    circuit = Circuit(
        id=str(uuid.uuid4()),
        panel_id=panel_id,
        differential_id=data.differential_id,
        name=data.name,
        usage=data.usage,
        location=data.location,
        phases=data.phases,
        position=len(panel.circuits) + 1,
    )
    db.add(circuit)
    db.commit()
    db.refresh(circuit)
    return circuit.to_dict()


@app.get("/api/panels/{panel_id}/circuits")
def list_circuits(panel_id: str, db: Session = Depends(get_db)):
    circuits = db.query(Circuit).filter(Circuit.panel_id == panel_id).all()
    return [c.to_dict() for c in circuits]


# ============ CALCULATION ENDPOINTS ============

@app.post("/api/calculations/current")
def calculate_current(request: CalculationRequest):
    if request.phases == 1:
        result = ElectricalEngine.calculate_current_single_phase(
            request.power_watts, request.voltage, request.power_factor
        )
    else:
        result = ElectricalEngine.calculate_current_three_phase(
            request.power_watts, request.voltage, request.power_factor
        )
    return {
        "formula": result.formula,
        "inputs": result.inputs,
        "result": result.result,
        "unit": result.unit,
        "hypotheses": result.hypotheses,
        "limits": result.limits,
        "missing_data": result.missing_data,
        "is_definitive": result.is_definitive,
    }


@app.post("/api/calculations/voltage-drop")
def calculate_voltage_drop(request: VoltageDropRequest):
    result = ElectricalEngine.calculate_voltage_drop(
        request.current, request.length, request.cross_section,
        request.voltage, request.phases
    )
    return {
        "voltage_drop_percent": result.voltage_drop_percent,
        "voltage_drop_volts": result.voltage_drop_volts,
        "is_acceptable": result.is_acceptable,
        "min_cross_section": result.min_cross_section,
    }


@app.post("/api/calculations/recommend-cross-section")
def recommend_cross_section(request: VoltageDropRequest):
    result = ElectricalEngine.recommend_cross_section(
        request.current, request.length, request.voltage
    )
    return result


# ============ RGIE ENDPOINTS ============

@app.get("/api/rgie/rules")
def list_rgie_rules():
    engine = RGIEEngine()
    return engine.to_dict()


@app.post("/api/rgie/check")
def check_rgie_compliance(installation_data: Dict):
    engine = RGIEEngine()
    outcomes = engine.check_all(installation_data)
    summary = engine.get_compliance_summary(outcomes)
    return {
        "outcomes": [
            {
                "rule_id": o.rule_id,
                "result": o.result.value,
                "message": o.message,
                "details": o.details,
            }
            for o in outcomes
        ],
        "summary": summary,
        "disclaimer": "Rules marked as 'non_validated' are placeholders. Do not use for compliance decisions.",
    }


# ============ DRAWING ENDPOINTS ============

@app.get("/api/drawing/symbols")
def list_symbols():
    engine = DrawingEngine()
    return engine.list_symbols()


@app.post("/api/drawing/single-line")
def generate_single_line(installation_data: Dict):
    engine = DrawingEngine(width=1000, height=800)
    svg = engine.generate_single_line_diagram(installation_data)
    return {"svg": svg}


@app.post("/api/drawing/panel-layout")
def generate_panel_layout(panel_data: Dict):
    engine = DrawingEngine(width=800, height=600)
    svg = engine.generate_panel_layout(panel_data)
    return {"svg": svg}


# ============ HEALTH CHECK ============

@app.get("/api/health")
def health_check():
    return {"status": "ok", "service": "ElecBE Studio API", "version": "0.1.0"}
