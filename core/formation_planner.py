"""
Formation planning and detection module
"""
import math
import numpy as np
import google.generativeai as genai


class FormationPlanner:
    """Handles formation type detection and offset computation"""

    FORMATION_TYPES = ["square", "line", "triangle"]

    def __init__(self, use_llm: bool = True):
        """
        Initialize formation planner
        
        Args:
            use_llm: Whether to use LLM for formation detection
        """
        self.use_llm = use_llm

    def detect_formation(self, command: str) -> str:
        """
        Detect formation type from natural language command
        
        Args:
            command: Natural language command describing formation
            
        Returns:
            Formation type string (square, line, or triangle)
        """
        if self.use_llm:
            return self._detect_formation_llm(command)
        else:
            return self._detect_formation_fallback(command)

    @staticmethod
    def _detect_formation_llm(command: str) -> str:
        """Use Gemini to detect formation type from natural language command"""
        prompt = f"""
        You are a drone formation planner. Identify the formation type from this command.
        Command: "{command}"

        Valid formations: square, line, triangle
        Return ONLY one word: square, line, or triangle.
        """
        try:
            model = genai.GenerativeModel("gemini-2.0-flash-exp")
            response = model.generate_content(prompt)
            formation = response.text.strip().lower()

            for valid_type in FormationPlanner.FORMATION_TYPES:
                if valid_type in formation:
                    return valid_type
            return "line"
        except Exception as e:
            print(f"LLM detection failed: {e}. Using fallback.")
            return FormationPlanner._detect_formation_fallback(command)

    @staticmethod
    def _detect_formation_fallback(command: str) -> str:
        """Fallback keyword-based formation detection"""
        cmd_lower = command.lower()
        if "square" in cmd_lower or "box" in cmd_lower:
            return "square"
        elif "triangle" in cmd_lower or "equilateral" in cmd_lower:
            return "triangle"
        return "line"

    @staticmethod
    def compute_offsets(formation_type: str, distance: float = 1.0) -> np.ndarray:
        """
        Compute position offsets for each drone in formation
        
        Args:
            formation_type: Type of formation (square, line, triangle)
            distance: Distance between drones
            
        Returns:
            Array of position offsets [N, 3] where N is number of drones
        """
        if formation_type == "square":
            return np.array([
                [0, 0, 0],  # Leader
                [distance, 0, 0],  # Front-right
                [0, distance, 0],  # Back-left
                [distance, distance, 0]  # Back-right
            ])
        elif formation_type == "triangle":
            height = math.sqrt(3) / 2 * distance
            return np.array([
                [0, 0, 0],  # Leader (apex)
                [distance, 0, 0],  # Base-right
                [distance / 2, height, 0],  # Base-left
                [distance / 2, height / 3, 0]  # Center
            ])
        else:  # line
            return np.array([
                [0, 0, 0],
                [distance, 0, 0],
                [2 * distance, 0, 0],
                [3 * distance, 0, 0]
            ])
