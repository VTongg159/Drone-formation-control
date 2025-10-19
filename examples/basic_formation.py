"""
Basic formation example - Simple line formation
"""
import sys
sys.path.append('..')

from config.config import Config
from simulation.simulator import DroneFormationSimulation


def main():
    """Run basic line formation simulation"""
    
    # Create configuration
    config = Config()
    
    # Customize settings
    config.DEFAULT_DURATION_SEC = 30  # Shorter simulation
    config.NUM_DRONES = 3  # Fewer drones
    config.FORMATION_CHANGE_INTERVAL = 15  # Change less frequently
    config.DEFAULT_GUI = True
    config.DEFAULT_PLOT = True
    
    print("\n" + "="*60)
    print("BASIC FORMATION EXAMPLE")
    print("="*60)
    print(f"Number of drones: {config.NUM_DRONES}")
    print(f"Duration: {config.DEFAULT_DURATION_SEC}s")
    print("Formation: Line")
    print("="*60 + "\n")
    
    # Run simulation
    simulation = DroneFormationSimulation(config)
    simulation.run()


if __name__ == "__main__":
    main()
