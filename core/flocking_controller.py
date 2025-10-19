"""
Flocking behavior controller implementing Reynolds boids model
"""
import numpy as np


class FlockingController:
    """Implements Reynolds flocking model (separation, alignment, cohesion)"""

    def __init__(self, neighbor_radius: float = 1.2, 
                 w_separation: float = 1.2,
                 w_alignment: float = 0.6,
                 w_cohesion: float = 0.35):
        """
        Initialize flocking controller
        
        Args:
            neighbor_radius: Distance threshold for considering neighbors
            w_separation: Weight for separation force
            w_alignment: Weight for alignment force
            w_cohesion: Weight for cohesion force
        """
        self.neighbor_radius = neighbor_radius
        self.w_separation = w_separation
        self.w_alignment = w_alignment
        self.w_cohesion = w_cohesion

    def compute_force(self, drone_idx: int, 
                     positions: np.ndarray, 
                     velocities: np.ndarray) -> np.ndarray:
        """
        Compute flocking force for a drone based on neighbors

        Args:
            drone_idx: Index of current drone
            positions: All drone positions [N, 3]
            velocities: All drone velocities [N, 3]

        Returns:
            Combined flocking force vector [3]
        """
        pos_i = positions[drone_idx]
        vel_i = velocities[drone_idx]
        n_drones = len(positions)

        separation = np.zeros(3)
        alignment = np.zeros(3)
        cohesion = np.zeros(3)
        neighbor_count = 0

        for j in range(n_drones):
            if j == drone_idx:
                continue

            diff = positions[j] - pos_i
            dist = np.linalg.norm(diff)

            if 1e-6 < dist < self.neighbor_radius:
                # Separation: inverse square law for stronger close-range repulsion
                separation -= diff / (dist ** 2)

                # Alignment: match neighbor velocities
                alignment += velocities[j]

                # Cohesion: move toward group center
                cohesion += positions[j]

                neighbor_count += 1

        # Average and compute final forces
        if neighbor_count > 0:
            alignment = (alignment / neighbor_count) - vel_i
            cohesion = (cohesion / neighbor_count) - pos_i

        return (self.w_separation * separation + 
                self.w_alignment * alignment + 
                self.w_cohesion * cohesion)

    def compute_forces_all(self, positions: np.ndarray, 
                          velocities: np.ndarray) -> np.ndarray:
        """
        Compute flocking forces for all drones
        
        Args:
            positions: All drone positions [N, 3]
            velocities: All drone velocities [N, 3]
            
        Returns:
            Array of forces for all drones [N, 3]
        """
        n_drones = len(positions)
        forces = np.zeros((n_drones, 3))
        
        for i in range(n_drones):
            forces[i] = self.compute_force(i, positions, velocities)
            
        return forces
