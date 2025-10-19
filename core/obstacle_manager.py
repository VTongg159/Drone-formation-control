"""
Obstacle management and avoidance
"""
import numpy as np
import pybullet as p
import pybullet_data


class ObstacleManager:
    """Manages creation and avoidance of obstacles"""

    def __init__(self, gui: bool = True, avoid_gain: float = 0.6,
                 avoid_radius: float = 0.8, max_repulsion: float = 1.2):
        """
        Initialize obstacle manager
        
        Args:
            gui: Whether GUI is enabled
            avoid_gain: Repulsion force gain
            avoid_radius: Distance threshold for avoidance
            max_repulsion: Maximum repulsion force magnitude
        """
        self.gui = gui
        self.avoid_gain = avoid_gain
        self.avoid_radius = avoid_radius
        self.max_repulsion = max_repulsion
        self.collision_ids = []
        self.visual_positions = []

    def create_obstacles(self):
        """Create collision bodies and visual markers"""
        p.setAdditionalSearchPath(pybullet_data.getDataPath())

        # Wall
        wall_shape = p.createCollisionShape(p.GEOM_BOX, halfExtents=[0.1, 2, 1])
        wall_body = p.createMultiBody(
            baseMass=0,
            baseCollisionShapeIndex=wall_shape,
            basePosition=[2.0, 0.0, 1.0]
        )
        self.collision_ids.append(wall_body)

        # Cylinder
        cylinder_shape = p.createCollisionShape(p.GEOM_CYLINDER, radius=0.2, height=1.0)
        cylinder_body = p.createMultiBody(
            baseMass=0,
            baseCollisionShapeIndex=cylinder_shape,
            basePosition=[0.5, 1.0, 0.5]
        )
        self.collision_ids.append(cylinder_body)

        # Box
        box_shape = p.createCollisionShape(p.GEOM_BOX, halfExtents=[0.2, 0.2, 0.2])
        box_body = p.createMultiBody(
            baseMass=0,
            baseCollisionShapeIndex=box_shape,
            basePosition=[-0.5, -1.0, 0.2]
        )
        self.collision_ids.append(box_body)

        # Apply colors if GUI enabled
        if self.gui:
            colors = [[0.8, 0.3, 0.3, 1], [0.3, 0.8, 0.3, 1], [0.3, 0.3, 0.8, 1]]
            for k, obs_id in enumerate(self.collision_ids):
                try:
                    p.changeVisualShape(obs_id, -1, rgbaColor=colors[k % len(colors)])
                except Exception:
                    pass

        # Additional visual-only obstacles
        self.visual_positions = [
            np.array([1.0, 1.0, 0.5]),
            np.array([-1.5, -1.0, 0.5])
        ]

        if self.gui:
            sphere_visual = p.createVisualShape(
                p.GEOM_SPHERE, radius=0.2, rgbaColor=[1, 0, 0, 1]
            )
            for pos in self.visual_positions:
                try:
                    p.createMultiBody(baseVisualShapeIndex=sphere_visual,
                                      basePosition=pos.tolist())
                except Exception:
                    pass

    def compute_avoidance_force(self, drone_pos: np.ndarray) -> np.ndarray:
        """
        Compute repulsion force from all obstacles
        
        Args:
            drone_pos: Current drone position [3]
            
        Returns:
            Total repulsion force vector [3]
        """
        total_repulsion = np.zeros(3)

        for obs_id in self.collision_ids:
            try:
                obs_pos, _ = p.getBasePositionAndOrientation(obs_id)
                obs_pos = np.array(obs_pos)

                diff = drone_pos - obs_pos
                dist = np.linalg.norm(diff)

                if dist > 1e-6 and dist < self.avoid_radius:
                    # Potential field: stronger as drone gets closer
                    repulsion_mag = self.avoid_gain * (1.0 / (dist + 1e-3) - 1.0 / self.avoid_radius)
                    repulsion_vec = (diff / dist) * repulsion_mag

                    # Clamp magnitude
                    if np.linalg.norm(repulsion_vec) > self.max_repulsion:
                        repulsion_vec = repulsion_vec / np.linalg.norm(repulsion_vec) * self.max_repulsion

                    total_repulsion += repulsion_vec
            except Exception:
                continue

        return total_repulsion

    def get_obstacle_positions(self) -> list:
        """
        Get positions of all obstacles
        
        Returns:
            List of obstacle positions
        """
        positions = []
        for obs_id in self.collision_ids:
            try:
                pos, _ = p.getBasePositionAndOrientation(obs_id)
                positions.append(np.array(pos))
            except Exception:
                continue
        return positions
