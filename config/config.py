"""
Configuration parameters for drone formation simulation
"""
from gym_pybullet_drones.utils.enums import DroneModel


class Config:
    """Main configuration class for drone simulation"""
    
    # Simulation parameters
    DEFAULT_DRONE = DroneModel("cf2x")
    DEFAULT_GUI = True
    DEFAULT_RECORD_VIDEO = False
    DEFAULT_PLOT = True
    DEFAULT_USER_DEBUG_GUI = False
    DEFAULT_OBSTACLES = True
    DEFAULT_SIMULATION_FREQ_HZ = 240
    DEFAULT_CONTROL_FREQ_HZ = 48
    DEFAULT_DURATION_SEC = 90
    DEFAULT_OUTPUT_FOLDER = 'results'
    DEFAULT_COLAB = False

    # Formation parameters
    NUM_DRONES = 4
    FORMATION_DISTANCE = 1.0
    FORMATION_CHANGE_INTERVAL = 10  # seconds

    # Control gains
    LEADER_GAIN = 0.8
    FORMATION_GAIN = 0.5
    AVOID_GAIN = 0.6
    AVOID_RADIUS = 0.8
    MAX_REPULSION = 1.2

    # Flocking parameters
    NEIGHBOR_RADIUS = 1.2
    W_SEPARATION = 1.2
    W_ALIGNMENT = 0.6
    W_COHESION = 0.35
    FLOCKING_WEIGHT = 0.5

    def update_from_args(self, args):
        """Update configuration from command line arguments"""
        for key, value in vars(args).items():
            attr_name = f"DEFAULT_{key.upper()}"
            if hasattr(self, attr_name):
                setattr(self, attr_name, value)
