"""
Main simulation controller
"""
import time
import random
import numpy as np

from config.config import Config
from core.formation_planner import FormationPlanner
from core.flocking_controller import FlockingController
from core.trajectory_generator import TrajectoryGenerator
from core.obstacle_manager import ObstacleManager
from environment.drone_env import DroneEnvironment
from utils.gemini_api import setup_gemini_api
from gym_pybullet_drones.utils.utils import sync


class DroneFormationSimulation:
    """Main simulation controller"""

    def __init__(self, config: Config):
        """
        Initialize simulation
        
        Args:
            config: Configuration object
        """
        self.config = config
        
        # Initialize components
        self.has_gemini = setup_gemini_api()
        self.formation_planner = FormationPlanner(use_llm=self.has_gemini)
        self.flocking_controller = FlockingController(
            neighbor_radius=config.NEIGHBOR_RADIUS,
            w_separation=config.W_SEPARATION,
            w_alignment=config.W_ALIGNMENT,
            w_cohesion=config.W_COHESION
        )
        self.trajectory_gen = TrajectoryGenerator()
        self.drone_env = DroneEnvironment(config)
        self.obstacle_manager = None

    def initialize(self):
        """Initialize environment and obstacles"""
        # Setup environment
        env, logger = self.drone_env.setup()
        
        # Setup obstacles
        if self.config.DEFAULT_OBSTACLES:
            self.obstacle_manager = ObstacleManager(
                gui=self.config.DEFAULT_GUI,
                avoid_gain=self.config.AVOID_GAIN,
                avoid_radius=self.config.AVOID_RADIUS,
                max_repulsion=self.config.MAX_REPULSION
            )
            self.obstacle_manager.create_obstacles()
        
        return env, logger

    def compute_leader_control(self, leader_pos: np.ndarray, 
                              leader_target: np.ndarray) -> np.ndarray:
        """
        Compute control action for leader drone
        
        Args:
            leader_pos: Current leader position
            leader_target: Target position for leader
            
        Returns:
            Control action [vx, vy, vz, yaw_rate]
        """
        # Formation keeping
        target_pos = leader_target + formation_offsets[drone_idx]
        formation_force = (target_pos - positions[drone_idx]) * self.config.FORMATION_GAIN

        # Flocking behavior
        flock_force = self.flocking_controller.compute_force(
            drone_idx, positions, velocities
        )

        # Combine forces
        total_force = formation_force + self.config.FLOCKING_WEIGHT * flock_force

        action = np.zeros(4)
        action[0:3] = total_force
        action[3] = 0.99
        return action

    def apply_obstacle_avoidance(self, action: np.ndarray, 
                                positions: np.ndarray) -> np.ndarray:
        """
        Apply obstacle avoidance to all drones
        
        Args:
            action: Current action array [N, 4]
            positions: Current drone positions [N, 3]
            
        Returns:
            Modified action array with avoidance forces
        """
        if self.obstacle_manager is None:
            return action

        for j in range(self.config.NUM_DRONES):
            avoid_force = self.obstacle_manager.compute_avoidance_force(positions[j])
            action[j, 0:3] += avoid_force

        return action

    def run(self):
        """Execute main simulation loop"""
        env, logger = self.initialize()

        # Initialize state
        obs, _ = self.drone_env.reset()
        action = np.zeros((self.config.NUM_DRONES, 4))

        current_formation = "line"
        formation_offsets = self.formation_planner.compute_offsets(
            current_formation, self.config.FORMATION_DISTANCE
        )

        # Control parameters
        ctrl_freq = getattr(env, "CTRL_FREQ", self.config.DEFAULT_CONTROL_FREQ_HZ)
        dt = 1.0 / ctrl_freq
        total_steps = int(self.config.DEFAULT_DURATION_SEC * ctrl_freq)

        # Track positions for velocity estimation
        prev_positions = np.array([obs[k][0:3].copy() for k in range(self.config.NUM_DRONES)])

        START = time.time()

        print("\n" + "="*60)
        print("DRONE FORMATION SIMULATION STARTED")
        print("="*60)

        # Main Control Loop
        for i in range(total_steps):
            current_time = i / ctrl_freq

            # Change formation periodically
            if i % int(self.config.FORMATION_CHANGE_INTERVAL * ctrl_freq) == 0:
                user_command = random.choice([
                    "form a horizontal line with 1 meter spacing",
                    "form a square with 1 meter side length",
                    "form an equilateral triangle with 1 meter side length"
                ])
                print(f"\n[t={current_time:.1f}s] User command: {user_command}")

                current_formation = self.formation_planner.detect_formation(user_command)
                formation_offsets = self.formation_planner.compute_offsets(
                    current_formation, self.config.FORMATION_DISTANCE
                )
                print(f"Formation: {current_formation}")

            # Get current state
            positions = np.array([obs[k][0:3].copy() for k in range(self.config.NUM_DRONES)])
            velocities = (positions - prev_positions) / max(dt, 1e-6)

            # Leader control
            leader_pos = positions[0]
            leader_target = self.trajectory_gen.compute_target(current_time)
            action[0] = self.compute_leader_control(leader_pos, leader_target)

            # Follower control
            for j in range(1, self.config.NUM_DRONES):
                action[j] = self.compute_follower_control(
                    j, positions, velocities, leader_target, formation_offsets
                )

            # Obstacle avoidance
            action = self.apply_obstacle_avoidance(action, positions)

            # Step simulation
            obs, reward, terminated, truncated, info = self.drone_env.step(action)
            prev_positions = positions.copy()

            # Logging
            if i % int(ctrl_freq) == 0:
                print(f"\n[t={current_time:.1f}s]")
                for j in range(self.config.NUM_DRONES):
                    pos = obs[j][0:3]
                    print(f"  Drone {j}: x={pos[0]:.2f}, y={pos[1]:.2f}, z={pos[2]:.2f}")

            for j in range(self.config.NUM_DRONES):
                logger.log(
                    drone=j,
                    timestamp=current_time,
                    state=obs[j],
                    control=np.hstack([action[j, 0:3], np.zeros(9)])
                )

            # Render and sync
            self.drone_env.render()
            if self.config.DEFAULT_GUI:
                sync(i, START, dt)

        # Cleanup
        self.drone_env.close()
        self.drone_env.save_logs("leader_follower")
        self.drone_env.plot_results()

        print("\n" + "="*60)
        print("SIMULATION COMPLETED SUCCESSFULLY!")
        print("="*60) action [vx, vy, vz, yaw_rate]
        """
        leader_direction = leader_target - leader_pos
        action = np.zeros(4)
        action[0:3] = leader_direction * self.config.LEADER_GAIN
        action[3] = 0.99
        return action

    def compute_follower_control(self, drone_idx: int, positions: np.ndarray,
                                velocities: np.ndarray, leader_target: np.ndarray,
                                formation_offsets: np.ndarray) -> np.ndarray:
        """
        Compute control action for follower drone
        
        Args:
            drone_idx: Index of follower drone
            positions: All drone positions
            velocities: All drone velocities
            leader_target: Leader's target position
            formation_offsets: Formation offset array
            
        Returns:
            Control
