"""
Unit tests for formation planner
"""
import pytest
import numpy as np
import sys
sys.path.append('..')

from core.formation_planner import FormationPlanner


class TestFormationPlanner:
    """Test cases for FormationPlanner class"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.planner = FormationPlanner(use_llm=False)
    
    def test_detect_formation_line(self):
        """Test line formation detection"""
        commands = [
            "form a line",
            "make a horizontal line",
            "arrange in line formation"
        ]
        for cmd in commands:
            result = self.planner.detect_formation(cmd)
            assert result == "line", f"Failed for command: {cmd}"
    
    def test_detect_formation_square(self):
        """Test square formation detection"""
        commands = [
            "form a square",
            "make a box formation",
            "arrange in square pattern"
        ]
        for cmd in commands:
            result = self.planner.detect_formation(cmd)
            assert result == "square", f"Failed for command: {cmd}"
    
    def test_detect_formation_triangle(self):
        """Test triangle formation detection"""
        commands = [
            "form a triangle",
            "make an equilateral triangle",
            "arrange in triangle formation"
        ]
        for cmd in commands:
            result = self.planner.detect_formation(cmd)
            assert result == "triangle", f"Failed for command: {cmd}"
    
    def test_compute_offsets_line(self):
        """Test line formation offset computation"""
        offsets = FormationPlanner.compute_offsets("line", distance=1.0)
        
        assert offsets.shape == (4, 3), "Wrong shape"
        assert np.allclose(offsets[0], [0, 0, 0]), "Leader offset wrong"
        assert np.allclose(offsets[1], [1, 0, 0]), "Second drone offset wrong"
        assert np.allclose(offsets[2], [2, 0, 0]), "Third drone offset wrong"
        assert np.allclose(offsets[3], [3, 0, 0]), "Fourth drone offset wrong"
    
    def test_compute_offsets_square(self):
        """Test square formation offset computation"""
        offsets = FormationPlanner.compute_offsets("square", distance=1.0)
        
        assert offsets.shape == (4, 3), "Wrong shape"
        assert np.allclose(offsets[0], [0, 0, 0]), "Leader offset wrong"
        assert offsets[1, 2] == 0, "All Z coordinates should be 0"
    
    def test_compute_offsets_triangle(self):
        """Test triangle formation offset computation"""
        offsets = FormationPlanner.compute_offsets("triangle", distance=1.0)
        
        assert offsets.shape == (4, 3), "Wrong shape"
        assert np.allclose(offsets[0], [0, 0, 0]), "Leader offset wrong"
        assert offsets[1, 2] == 0, "All Z coordinates should be 0"
    
    def test_compute_offsets_custom_distance(self):
        """Test offset computation with custom distance"""
        distance = 2.5
        offsets = FormationPlanner.compute_offsets("line", distance=distance)
        
        assert np.allclose(offsets[1, 0], distance), "Distance not applied correctly"
        assert np.allclose(offsets[2, 0], 2 * distance), "Distance scaling wrong"
    
    def test_invalid_formation_defaults_to_line(self):
        """Test that invalid formation types default to line"""
        result = self.planner._detect_formation_fallback("random gibberish")
        assert result == "line", "Should default to line formation"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
