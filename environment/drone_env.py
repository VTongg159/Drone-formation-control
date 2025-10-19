"""
Drone environment setup and initialization
"""
import numpy as np
from gym_pybullet_drones.utils.enums import Physics
from gym_pybullet_drones.envs.VelocityAviary import VelocityAviary
from gym_pybullet_drones.utils.Logger import Logger


class DroneEnvironment:
    """Wrapper for drone simulation environment"""

    def __init__(self, config):
        """
        Initialize drone environment
        
        Args:
            config: Configuration object
        """
        self.config = config
        self.env = None
        self.logger = None

    def setup(self):
        """Set up simulation environment and logger"""
        # Initial positions
        init_xyzs = np.array([
            [0.0, 0.0, 0.3],
            [0.5, 0.0, 0.3],
            [1.0, 0.0, 0.3],
            [1.5, 0.0, 0.3]
        ])
        init_rpys = np.zeros((self.config.NUM_DRONES, 3))

        # Create environment
        self.env = VelocityAviary(
            drone_model=self.config.DEFAULT_DRONE,
            num_drones=self.config.NUM_DRONES,
            initial_xyzs=init_xyzs,
            initial_rpys=init_rpys,
            physics=Physics.PYB,
            neighbourhood_radius=10,
            pyb_freq=self.config.DEFAULT_SIMULATION_FREQ_HZ,
            ctrl_freq=self.config.DEFAULT_CONTROL_FREQ_HZ,
            gui=self.config.DEFAULT_GUI,
            record=self.config.DEFAULT_RECORD_VIDEO,
            obstacles=self.config.DEFAULT_OBSTACLES,
            user_debug_gui=self.config.DEFAULT_USER_DEBUG_GUI
        )

        # Create logger
        self.logger = Logger(
            logging_freq_hz=self.config.DEFAULT_CONTROL_FREQ_HZ,
            num_drones=self.config.NUM_DRONES,
            output_folder=self.config.DEFAULT_OUTPUT_FOLDER,
            colab=self.config.DEFAULT_COLAB
        )

        return self.env, self.logger

    def reset(self):
        """Reset environment to initial state"""
        if self.env is None:
            raise RuntimeError("Environment not initialized. Call setup() first.")
        return self.env.reset()

    def step(self, action):
        """
        Step the simulation
        
        Args:
            action: Action array for all drones
            
        Returns:
            obs, reward, terminated, truncated, info
        """
        if self.env is None:
            raise RuntimeError("Environment not initialized. Call setup() first.")
        return self.env.step(action)

    def render(self):
        """Render the environment"""
        if self.env is not None:
            self.env.render()

    def close(self):
        """Close the environment"""
        if self.env is not None:
            self.env.close()

    def save_logs(self, filename: str = "leader_follower"):
        """
        Save logged data
        
        Args:
            filename: Base filename for saved data
        """
        if self.logger is not None:
            self.logger.save_as_csv(filename)

    def plot_results(self):
        """Plot simulation results"""
        if self.logger is not None and self.config.DEFAULT_PLOT:
            self.logger.plot()
