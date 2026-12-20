"""Project and installation models for ElecBE Studio"""
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, ForeignKey, Text, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime
import uuid

Base = declarative_base()


def generate_id():
    return str(uuid.uuid4())


class Project(Base):
    __tablename__ = "projects"

    id = Column(String, primary_key=True, default=generate_id)
    name = Column(String, nullable=False)
    address = Column(String)
    client = Column(String)
    installer = Column(String)
    date = Column(DateTime, default=datetime.utcnow)
    building_type = Column(String)  # house, apartment, etc.
    year = Column(Integer)
    is_renovation = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    installation = relationship("Installation", back_populates="project", uselist=False, cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "address": self.address,
            "client": self.client,
            "installer": self.installer,
            "date": self.date.isoformat() if self.date else None,
            "building_type": self.building_type,
            "year": self.year,
            "is_renovation": self.is_renovation,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }


class Installation(Base):
    __tablename__ = "installations"

    id = Column(String, primary_key=True, default=generate_id)
    project_id = Column(String, ForeignKey("projects.id"), nullable=False)
    connection_type = Column(String)  # single_phase_230, three_phase_3x230, three_phase_3x400_n
    network_operator = Column(String)  # Fluvius, Sibelga, ORES, RESA
    supply_characteristics = Column(JSON)
    earth_connection = Column(String)  # TT, TN, IT
    regulation_version = Column(String, default="RGIE_2024")

    project = relationship("Project", back_populates="installation")
    supply = relationship("Supply", back_populates="installation", uselist=False, cascade="all, delete-orphan")
    panels = relationship("ElectricalPanel", back_populates="installation", cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id": self.id,
            "project_id": self.project_id,
            "connection_type": self.connection_type,
            "network_operator": self.network_operator,
            "supply_characteristics": self.supply_characteristics,
            "earth_connection": self.earth_connection,
            "regulation_version": self.regulation_version,
        }


class Supply(Base):
    __tablename__ = "supplies"

    id = Column(String, primary_key=True, default=generate_id)
    installation_id = Column(String, ForeignKey("installations.id"), nullable=False)
    voltage = Column(Float)  # 230 or 400
    phases = Column(Integer)  # 1 or 3
    has_neutral = Column(Boolean, default=True)
    frequency = Column(Float, default=50.0)
    max_current = Column(Float)
    contracted_power = Column(Float)

    installation = relationship("Installation", back_populates="supply")

    def to_dict(self):
        return {
            "id": self.id,
            "installation_id": self.installation_id,
            "voltage": self.voltage,
            "phases": self.phases,
            "has_neutral": self.has_neutral,
            "frequency": self.frequency,
            "max_current": self.max_current,
            "contracted_power": self.contracted_power,
        }


class ElectricalPanel(Base):
    __tablename__ = "electrical_panels"

    id = Column(String, primary_key=True, default=generate_id)
    installation_id = Column(String, ForeignKey("installations.id"), nullable=False)
    name = Column(String, nullable=False)
    panel_type = Column(String, default="main")  # main, secondary
    location = Column(String)
    rows = Column(Integer, default=1)
    modules_per_row = Column(Integer, default=12)

    installation = relationship("Installation", back_populates="panels")
    differentials = relationship("Differential", back_populates="panel", cascade="all, delete-orphan")
    circuits = relationship("Circuit", back_populates="panel", cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id": self.id,
            "installation_id": self.installation_id,
            "name": self.name,
            "panel_type": self.panel_type,
            "location": self.location,
            "rows": self.rows,
            "modules_per_row": self.modules_per_row,
        }


class Differential(Base):
    __tablename__ = "differentials"

    id = Column(String, primary_key=True, default=generate_id)
    panel_id = Column(String, ForeignKey("electrical_panels.id"), nullable=False)
    name = Column(String)
    rating = Column(Float)  # 30mA, 300mA
    type = Column(String, default="A")  # A, AC, F, B
    phases = Column(Integer, default=2)
    position = Column(Integer)  # modular position

    panel = relationship("ElectricalPanel", back_populates="differentials")
    circuits = relationship("Circuit", back_populates="differential")

    def to_dict(self):
        return {
            "id": self.id,
            "panel_id": self.panel_id,
            "name": self.name,
            "rating": self.rating,
            "type": self.type,
            "phases": self.phases,
            "position": self.position,
        }


class Circuit(Base):
    __tablename__ = "circuits"

    id = Column(String, primary_key=True, default=generate_id)
    panel_id = Column(String, ForeignKey("electrical_panels.id"), nullable=False)
    differential_id = Column(String, ForeignKey("differentials.id"))
    name = Column(String, nullable=False)
    usage = Column(String)  # lighting, sockets, mixed, oven, etc.
    location = Column(String)
    position = Column(Integer)
    phases = Column(String, default="L")  # L, L1, L2, L3
    is_dedicated = Column(Boolean, default=False)

    panel = relationship("ElectricalPanel", back_populates="circuits")
    differential = relationship("Differential", back_populates="circuits")
    protections = relationship("Protection", back_populates="circuit", cascade="all, delete-orphan", uselist=False)
    cable = relationship("Cable", back_populates="circuit", cascade="all, delete-orphan", uselist=False)
    equipment = relationship("Equipment", back_populates="circuit", cascade="all, delete-orphan")
    points = relationship("ElectricalPoint", back_populates="circuit", cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id": self.id,
            "panel_id": self.panel_id,
            "differential_id": self.differential_id,
            "name": self.name,
            "usage": self.usage,
            "location": self.location,
            "position": self.position,
            "phases": self.phases,
            "is_dedicated": self.is_dedicated,
        }


class Protection(Base):
    __tablename__ = "protections"

    id = Column(String, primary_key=True, default=generate_id)
    circuit_id = Column(String, ForeignKey("circuits.id"), nullable=False)
    protection_type = Column(String)  # circuit_breaker, fuse
    rating = Column(Float)  # in Amperes
    breaking_capacity = Column(Float)  # kA
    curve = Column(String, default="C")  # B, C, D
    poles = Column(Integer, default=1)

    circuit = relationship("Circuit", back_populates="protections")

    def to_dict(self):
        return {
            "id": self.id,
            "circuit_id": self.circuit_id,
            "protection_type": self.protection_type,
            "rating": self.rating,
            "breaking_capacity": self.breaking_capacity,
            "curve": self.curve,
            "poles": self.poles,
        }


class Cable(Base):
    __tablename__ = "cables"

    id = Column(String, primary_key=True, default=generate_id)
    circuit_id = Column(String, ForeignKey("circuits.id"), nullable=False)
    cross_section = Column(Float)  # mm²
    conductors = Column(Integer, default=3)  # number of conductors
    length = Column(Float)  # in meters
    cable_type = Column(String, default="XVMB")  # cable type
    installation_method = Column(String, default="conduit")  # installation method

    circuit = relationship("Circuit", back_populates="cable")

    def to_dict(self):
        return {
            "id": self.id,
            "circuit_id": self.circuit_id,
            "cross_section": self.cross_section,
            "conductors": self.conductors,
            "length": self.length,
            "cable_type": self.cable_type,
            "installation_method": self.installation_method,
        }


class Equipment(Base):
    __tablename__ = "equipment"

    id = Column(String, primary_key=True, default=generate_id)
    circuit_id = Column(String, ForeignKey("circuits.id"), nullable=False)
    name = Column(String, nullable=False)
    equipment_type = Column(String)  # oven, washing_machine, heat_pump, etc.
    power = Column(Float)  # in Watts
    location = Column(String)
    manufacturer = Column(String)
    reference = Column(String)

    circuit = relationship("Circuit", back_populates="equipment")

    def to_dict(self):
        return {
            "id": self.id,
            "circuit_id": self.circuit_id,
            "name": self.name,
            "equipment_type": self.equipment_type,
            "power": self.power,
            "location": self.location,
            "manufacturer": self.manufacturer,
            "reference": self.reference,
        }


class ElectricalPoint(Base):
    __tablename__ = "electrical_points"

    id = Column(String, primary_key=True, default=generate_id)
    circuit_id = Column(String, ForeignKey("circuits.id"), nullable=False)
    point_type = Column(String)  # socket, switch, light, etc.
    location = Column(String)
    room = Column(String)
    x = Column(Float, default=0)
    y = Column(Float, default=0)
    floor = Column(Integer, default=0)
    label = Column(String)

    circuit = relationship("Circuit", back_populates="points")

    def to_dict(self):
        return {
            "id": self.id,
            "circuit_id": self.circuit_id,
            "point_type": self.point_type,
            "location": self.location,
            "room": self.room,
            "x": self.x,
            "y": self.y,
            "floor": self.floor,
            "label": self.label,
        }
