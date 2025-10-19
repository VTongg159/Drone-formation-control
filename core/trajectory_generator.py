"""
Trajectory generation for leader drone
"""
import math
import numpy as np


class TrajectoryGenerator:
    """Generates complex trajectories for leader drone"""

    def __init__(self):
        """Initialize trajectory generator"""
        pass

    def compute_target(self, t: float) -> np.ndarray:
        """
        Compute target position based on time with smooth transitions
        
        Args:
            t: Current time in seconds
            
        Returns:
            Target position [x, y, z]
        """
        if t < 20:
            # Circular path
            return np.array([
                2.0 * math.cos(0.3 * t),
                2.0 * math.sin(0.3 * t),
                0.6 + 0.2 * math.sin(0.1 * t)
            ])
        elif t < 40:
            # Figure-8 pattern
            return np.array([
                2.0 * math.sin(0.3 * t),
                2.0 * math.sin(0.3 * t) * math.cos(0.3 * t),
                0.8
            ])
        else:
            # Expanding spiral
            r = 1.0 + 0.05 * (t - 40)
            return np.array([
                r * math.cos(0.3 * t),
                r * math.sin(0.3 * t),
                0.8 + 0.3 * math.sin(0.2 * t)
            ])

    def compute_circular_path(self, t: float, radius: float = 2.0, 
                             height: float = 0.8, 
                             angular_vel: float = 0.3) -> np.ndarray:
        """
        Generate circular trajectory
        
        Args:
            t: Current time
            radius: Circle radius
            height: Base height
            angular_vel: Angular velocity
            
        Returns:
            Target position [x, y, z]
        """
        return np.array([
            radius * math.cos(angular_vel * t),
            radius * math.sin(angular_vel * t),
            height
        ])

    def compute_figure8_path(self, t: float, scale: float = 2.0,
                            height: float = 0.8,
                            angular_vel: float = 0.3) -> np.ndarray:
        """
        Generate figure-8 trajectory
        
        Args:
            t: Current time
            scale: Path scale
            height: Base height
            angular_vel: Angular velocity
            
        Returns:
            Target position [x, y, z]
        """
        return np.array([
            scale * math.sin(angular_vel * t),
            scale * math.sin(angular_vel * t) * math.cos(angular_vel * t),
            height
        ])

    def compute_spiral_path(self, t: float, initial_radius: float = 1.0,
                           expansion_rate: float = 0.05,
                           height: float = 0.8,
                           angular_vel: float = 0.3) -> np.ndarray:
        """
        Generate expanding spiral trajectory
        
        Args:
            t: Current time
            initial_radius: Starting radius
            expansion_rate: How fast radius grows
            height: Base height
            angular_vel: Angular velocity
            
        Returns:
            Target position [x, y, z]
        """
        r = initial_radius + expansion_rate * t
        return np.array([
            r * math.cos(angular_vel * t),
            r * math.sin(angular_vel * t),
            height + 0.3 * math.sin(0.2 * t)
        ])
