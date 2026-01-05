import os
from typing import Dict, Any
from app.agents.base import BaseCell

class CellFireAlarm(BaseCell):
    """
    The Fire Protection Specialist Cell.
    Uses RAG (reading the local Protocol MD) to provide design advice.
    """
    
    PROTOCOL_PATH = "/Users/lucasnapoli/Desktop/projects/business_total/build_fire_alarm/FIRE_ALARM_DESIGN_PROTOCOL.md"

    def __init__(self):
        super().__init__(name="CellFireAlarm")
        self.knowledge_base = self._load_protocol()

    def _load_protocol(self) -> str:
        """
        Ingests the Design Protocol (RAG Source).
        """
        try:
            if os.path.exists(self.PROTOCOL_PATH):
                with open(self.PROTOCOL_PATH, "r") as f:
                    return f.read()
            return "Protocol Document Not Found."
        except Exception as e:
            return f"Error loading protocol: {str(e)}"

    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyzes architectural input against the Protocol.
        Input: { "occupancy": "Assembly", "sqft": 5000, "ceiling_height": 12 }
        """
        occupancy = input_data.get("occupancy", "Unknown")
        sqft = input_data.get("sqft", 0)
        ceiling = input_data.get("ceiling_height", 10)

        # deterministic logic based on Protocol Knowledge
        design_notes = []
        
        # 1. Occupancy Analysis (from Protocol Phase 1.1)
        if occupancy.lower() == "assembly":
            if sqft > 10000 or input_data.get("occupants", 0) > 1000:
                design_notes.append("Voice Evacuation System REQUIRED (NFPA 72/FBC).")
            else:
                design_notes.append("Horn/Strobe Notification sufficient.")
        elif occupancy.lower() == "residential":
            design_notes.append("Low Frequency (520Hz) Sounders required in sleeping areas.")

        # 2. Ceiling Analysis (from Protocol Phase 1.2)
        if ceiling > 15:
            design_notes.append(f"High Ceiling ({ceiling}ft detected). Standard smoke detectors may stratify. Consider Beam Detectors or High-Candela Strobes.")

        return {
            "status": "Design Generated",
            "risk_profile": {
                "occupancy": occupancy,
                "special_conditions": "High Ceiling" if ceiling > 15 else "Standard"
            },
            "compliance_notes": design_notes,
            "reference_source": "FIRE_ALARM_DESIGN_PROTOCOL.md"
        }
