"""SVG Drawing engine for electrical schematics

Generates vector schematics from structured installation data.
Symbols are reusable SVG components.
"""
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
import html


@dataclass
class SVGSymbol:
    """Reusable SVG symbol definition"""
    name: str
    svg_content: str
    width: float
    height: float
    validated: bool = False


@dataclass
class DrawingElement:
    """A drawable element on the schematic"""
    id: str
    symbol: str  # symbol name
    x: float
    y: float
    label: str = ""
    rotation: float = 0
    properties: Dict = None

    def __post_init__(self):
        if self.properties is None:
            self.properties = {}


class DrawingEngine:
    """Engine for generating electrical schematics as SVG"""

    # Standard symbol library - Belgian electrical symbols
    # NOTE: Symbols are basic representations. For official use,
    # symbols must be validated against NBN standards.
    SYMBOLS = {
        "circuit_breaker": SVGSymbol(
            name="circuit_breaker",
            svg_content='<rect x="-8" y="-12" width="16" height="24" fill="white" stroke="black" stroke-width="2"/><line x1="-8" y1="-6" x2="8" y2="-6" stroke="black" stroke-width="1"/><line x1="-8" y1="6" x2="8" y2="6" stroke="black" stroke-width="1"/>',
            width=16,
            height=24,
            validated=False,
        ),
        "differential": SVGSymbol(
            name="differential",
            svg_content='<rect x="-10" y="-15" width="20" height="30" fill="white" stroke="black" stroke-width="2"/><text x="0" y="5" text-anchor="middle" font-size="10">Δ</text>',
            width=20,
            height=30,
            validated=False,
        ),
        "socket": SVGSymbol(
            name="socket",
            svg_content='<circle cx="0" cy="0" r="6" fill="white" stroke="black" stroke-width="2"/><circle cx="-2" cy="-2" r="1" fill="black"/><circle cx="2" cy="-2" r="1" fill="black"/><circle cx="0" cy="2" r="1" fill="black"/>',
            width=12,
            height=12,
            validated=False,
        ),
        "light": SVGSymbol(
            name="light",
            svg_content='<circle cx="0" cy="0" r="8" fill="yellow" stroke="black" stroke-width="2"/><line x1="-6" y1="-6" x2="6" y2="6" stroke="black" stroke-width="1"/><line x1="-6" y1="6" x2="6" y2="-6" stroke="black" stroke-width="1"/>',
            width=16,
            height=16,
            validated=False,
        ),
        "switch": SVGSymbol(
            name="switch",
            svg_content='<circle cx="0" cy="0" r="4" fill="white" stroke="black" stroke-width="2"/><line x1="0" y1="-4" x2="8" y2="-12" stroke="black" stroke-width="2"/>',
            width=12,
            height=16,
            validated=False,
        ),
        "panel": SVGSymbol(
            name="panel",
            svg_content='<rect x="-15" y="-20" width="30" height="40" fill="white" stroke="black" stroke-width="2"/><text x="0" y="5" text-anchor="middle" font-size="8">TABLEAU</text>',
            width=30,
            height=40,
            validated=False,
        ),
        "meter": SVGSymbol(
            name="meter",
            svg_content='<circle cx="0" cy="0" r="12" fill="white" stroke="black" stroke-width="2"/><text x="0" y="4" text-anchor="middle" font-size="8">kWh</text>',
            width=24,
            height=24,
            validated=False,
        ),
        "earth": SVGSymbol(
            name="earth",
            svg_content='<line x1="0" y1="-10" x2="0" y2="0" stroke="black" stroke-width="2"/><line x1="-8" y1="0" x2="8" y2="0" stroke="black" stroke-width="2"/><line x1="-5" y1="4" x2="5" y2="4" stroke="black" stroke-width="2"/><line x1="-2" y1="8" x2="2" y2="8" stroke="black" stroke-width="2"/>',
            width=16,
            height=20,
            validated=False,
        ),
    }

    def __init__(self, width: int = 800, height: int = 600):
        self.width = width
        self.height = height
        self.elements: List[DrawingElement] = []

    def add_element(self, element: DrawingElement):
        self.elements.append(element)

    def add_symbol(self, symbol_name: str, x: float, y: float, label: str = "", **properties) -> DrawingElement:
        """Add a symbol to the drawing"""
        element = DrawingElement(
            id=f"elem_{len(self.elements)}",
            symbol=symbol_name,
            x=x,
            y=y,
            label=label,
            properties=properties,
        )
        self.elements.append(element)
        return element

    def generate_svg(self, title: str = "Electrical Schematic") -> str:
        """Generate complete SVG document"""
        svg_parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{self.height}" viewBox="0 0 {self.width} {self.height}">',
            f'<rect width="{self.width}" height="{self.height}" fill="white"/>',
            f'<text x="{self.width/2}" y="30" text-anchor="middle" font-size="18" font-weight="bold">{html.escape(title)}</text>',
            '<g id="symbols">',
        ]
        
        for element in self.elements:
            symbol = self.SYMBOLS.get(element.symbol)
            if not symbol:
                continue
            transform = f"translate({element.x}, {element.y})"
            if element.rotation:
                transform += f" rotate({element.rotation})"
            svg_parts.append(f'<g transform="{transform}">')
            svg_parts.append(symbol.svg_content)
            if element.label:
                svg_parts.append(f'<text x="0" y="{symbol.height/2 + 12}" text-anchor="middle" font-size="10">{html.escape(element.label)}</text>')
            svg_parts.append('</g>')
        
        svg_parts.append('</g>')
        
        # Add disclaimer
        svg_parts.append(f'<text x="10" y="{self.height - 10}" font-size="8" fill="gray">Généré par ElecBE Studio - Symboles non validés contre les normes NBN</text>')
        svg_parts.append('</svg>')
        
        return "\n".join(svg_parts)

    def generate_single_line_diagram(self, installation_data: Dict) -> str:
        """Generate a single-line diagram from installation data"""
        self.elements.clear()
        
        # Layout positions
        x_supply = 100
        x_meter = 250
        x_panel = 450
        y_main = 150
        y_branch_start = 250
        
        # Supply
        self.add_symbol("meter", x_supply, y_main, "Compteur")
        
        # Connection line
        # Panel
        self.add_symbol("panel", x_panel, y_main, installation_data.get("panel_name", "Tableau"))
        
        # Earth connection
        self.add_symbol("earth", x_panel, y_main + 80, "Terre")
        
        # Circuits
        circuits = installation_data.get("circuits", [])
        y_offset = y_branch_start
        for i, circuit in enumerate(circuits[:10]):  # Limit to 10 for layout
            x_circuit = x_panel - 150 + (i * 35)
            self.add_symbol("circuit_breaker", x_circuit, y_offset, circuit.get("name", f"C{i+1}"))
            y_offset += 50
        
        return self.generate_svg(title=f"Schéma unifilaire - {installation_data.get('project_name', 'Projet')}")

    def generate_panel_layout(self, panel_data: Dict) -> str:
        """Generate electrical panel layout diagram"""
        self.elements.clear()
        
        rows = panel_data.get("rows", 1)
        modules_per_row = panel_data.get("modules_per_row", 12)
        
        module_width = 18
        module_height = 45
        start_x = 50
        start_y = 80
        
        position = 1
        for row in range(rows):
            y = start_y + row * (module_height + 10)
            for col in range(modules_per_row):
                x = start_x + col * (module_width + 2)
                # Check if there's a component at this position
                component = self._get_component_at_position(panel_data, position)
                if component:
                    symbol_name = component.get("symbol", "circuit_breaker")
                    label = component.get("label", str(position))
                    self.add_symbol(symbol_name, x + module_width/2, y + module_height/2, label)
                position += 1
        
        return self.generate_svg(title=f"Disposition - {panel_data.get('name', 'Tableau')}")

    def _get_component_at_position(self, panel_data: Dict, position: int) -> Optional[Dict]:
        """Find component at a given modular position"""
        components = panel_data.get("components", [])
        for comp in components:
            if comp.get("position") == position:
                return comp
        return None

    def export_svg_file(self, svg_content: str, filepath: str):
        """Export SVG to file"""
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(svg_content)

    def get_symbol_info(self, symbol_name: str) -> Optional[Dict]:
        """Get information about a symbol"""
        symbol = self.SYMBOLS.get(symbol_name)
        if not symbol:
            return None
        return {
            "name": symbol.name,
            "width": symbol.width,
            "height": symbol.height,
            "validated": symbol.validated,
        }

    def list_symbols(self) -> List[Dict]:
        """List all available symbols"""
        return [
            {
                "name": s.name,
                "validated": s.validated,
                "width": s.width,
                "height": s.height,
            }
            for s in self.SYMBOLS.values()
        ]
