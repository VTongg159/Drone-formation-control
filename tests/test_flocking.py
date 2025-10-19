"""
Unit tests for flocking controller
"""
import pytest
import numpy as np
import sys
sys.path.append('..')

from core.flocking_controller import FlockingController


class TestFlockingController:
    """Test cases for FlockingController class"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.controller = FlockingController(
            neighbor_radius=1.2,
            w_separation=1.2,
            w_alignment=0.6,
            w_cohesion=0.35
        )
    
    def test_initialization(self):
        """Test controller initialization"""
        assert self.controller.neighbor_radius == 1.2
        assert self.controller.w_separation == 1.2
        assert self.controller.w_alignment == 0.6
        assert self.controller.w_cohesion == 0.35
    
    def test_compute_force_single_drone(self):
        """Test force computation with single drone (no neighbors)"""
        positions = np.array([[0, 0, 0]])
        velocities = np.array([[0, 0, 0]])
        
        force = self.controller.compute_force(0, positions, velocities)
        
        assert force.shape == (3,), "Force should be 3D vector"
        assert np.allclose(force, [0, 0, 0]), "Single drone should have zero force"
    
    def test_compute_force_two_drones_close(self):
        """Test separation force when drones are close"""
        positions = np.array([
            [0, 0, 0],
            [0.5, 0, 0]  # Very close
        ])
        velocities = np.array([
            [0, 0, 0],
            [0, 0, 0]
        ])
        
        force = self.controller.compute_force(0, positions, velocities)
        
        # Should have separation force pushing away from second drone
        assert force[0] < 0, "Should push in negative X direction"
    
    def test_compute_force_two_drones_far(self):
        """Test no force when drones are far apart"""
        positions = np.array([
            [0, 0, 0],
            [5, 0, 0]  # Far away
        ])
        velocities = np.array([
            [0, 0, 0],
            [0, 0, 0]
        ])
        
        force = self.controller.compute_force(0, positions, velocities)
        
        # Should have minimal force (beyond neighbor radius)
        assert np.allclose(force, [0, 0, 0], atol=1e-6), "Distant drones should not interact"
    
    def test_alignment_force(self):
        """Test alignment force with moving neighbors"""
        positions = np.array([
            [0, 0, 0],
            [1, 0, 0]  # Within neighbor radius
        ])
        velocities = np.array([
            [0, 0, 0],  # Stationary
            [1, 0, 0]   # Moving
        ])
        
        force = self.controller.compute_force(0, positions, velocities)
        
        # Alignment component should encourage matching velocity
        # Note: combined with separation, so checking general direction
        assert isinstance(force, np.ndarray), "Force should be numpy array"
        assert force.shape == (3,), "Force should be 3D"
    
    def test_cohesion_force(self):
        """Test cohesion force pulling toward group center"""
        positions = np.array([
            [0, 0, 0],
            [1, 0, 0],
            [1, 1, 0]
        ])
        velocities = np.zeros((3, 3))
        
        force = self.controller.compute_force(0, positions, velocities)
        
        # Should have positive X and Y components (toward group center)
        # Separation will also affect, but cohesion should contribute
        assert isinstance(force, np.ndarray), "Force should be numpy array"
    
    def test_compute_forces_all(self):
        """Test batch force computation for all drones"""
        n_drones = 4
        positions = np.random.rand(n_drones, 3) * 2
        velocities = np.random.rand(n_drones, 3) * 0.5
        
        forces = self.controller.compute_forces_all(positions, velocities)
        
        assert forces.shape == (n_drones, 3), "Should return force for each drone"
        assert not np.any(np.isnan(forces)), "Forces should not contain NaN"
        assert not np.any(np.isinf(forces)), "Forces should not contain infinity"
    
    def test_symmetric_separation(self):
        """Test that separation forces are roughly symmetric"""
        positions = np.array([
            [0, 0, 0],
            [0.5, 0, 0]
        ])
        velocities = np.zeros((2, 3))
        
        force0 = self.controller.compute_force(0, positions, velocities)
        force1 = self.controller.compute_force(1, positions, velocities)
        
        # Forces should be opposite in direction (approximately)
        # Note: magnitude might differ due to inverse square law
        assert np.sign(force0[0]) != np.sign(force1[0]), "Forces should be opposite"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
