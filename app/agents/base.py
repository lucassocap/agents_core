from abc import ABC, abstractmethod
from typing import Any, Dict
from app.core.config import settings

class BaseCell(ABC):
    """
    Abstract Base Class for all Cicuma Cells (formerly Agents).
    A Cell is a deterministic unit of logic that powers downstream applications (Netora).
    """
    
    def __init__(self, name: str):
        self.name = name
        self.config = settings
        
    @abstractmethod
    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Main execution logic for the cell.
        Takes a dictionary of input data (context) and returns a result dictionary.
        """
        pass
    
    def log(self, message: str, level: str = "INFO"):
        """
        Standardized logging format.
        """
        print(f"[{level}] [CELL:{self.name}] {message}")

    async def run_safely(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Wrapper to handle errors gracefully.
        """
        try:
            self.log(f"Starting execution with input keys: {list(input_data.keys())}")
            result = await self.process(input_data)
            self.log("Execution completed successfully")
            return {"success": True, "cell": self.name, "output": result}
        except Exception as e:
            self.log(f"Execution failed: {str(e)}", level="ERROR")
            return {"success": False, "cell": self.name, "error": str(e)}
