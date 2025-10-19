"""
Main entry point for drone formation simulation
"""
import argparse
from config.config import Config
from simulation.simulator import DroneFormationSimulation
from gym_pybullet_drones.utils.enums import DroneModel
from gym_pybullet_drones.utils.utils import str2bool


def parse_arguments():
    """Parse command line arguments"""
    parser = argparse.ArgumentParser(
        description='Leader-Follower Drone Formation Control with Flocking + Gemini'
    )
    parser.add_argument('--drone', default=Config.DEFAULT_DRONE, type=DroneModel,
                       help='Drone model (default: cf2x)')
    parser.add_argument('--gui', default=Config.DEFAULT_GUI, type=str2bool,
                       help='Enable GUI (default: True)')
    parser.add_argument('--record_video', default=Config.DEFAULT_RECORD_VIDEO, type=str2bool,
                       help='Record video (default: False)')
    parser.add_argument('--plot', default=Config.DEFAULT_PLOT, type=str2bool,
                       help='Plot results (default: True)')
    parser.add_argument('--user_debug_gui', default=Config.DEFAULT_USER_DEBUG_GUI, type=str2bool,
                       help='Enable user debug GUI (default: False)')
    parser.add_argument('--obstacles', default=Config.DEFAULT_OBSTACLES, type=str2bool,
                       help='Enable obstacles (default: True)')
    parser.add_argument('--simulation_freq_hz', default=Config.DEFAULT_SIMULATION_FREQ_HZ, type=int,
                       help='Simulation frequency in Hz (default: 240)')
    parser.add_argument('--control_freq_hz', default=Config.DEFAULT_CONTROL_FREQ_HZ, type=int,
                       help='Control frequency in Hz (default: 48)')
    parser.add_argument('--duration_sec', default=Config.DEFAULT_DURATION_SEC, type=int,
                       help='Simulation duration in seconds (default: 90)')
    parser.add_argument('--output_folder', default=Config.DEFAULT_OUTPUT_FOLDER, type=str,
                       help='Output folder for results (default: results)')
    parser.add_argument('--colab', default=Config.DEFAULT_COLAB, type=bool,
                       help='Running in Colab (default: False)')

    return parser.parse_args()


def main():
    """Main execution function"""
    # Parse arguments
    args = parse_arguments()

    # Create and update configuration
    config = Config()
    config.update_from_args(args)

    # Print configuration
    print("\n" + "="*60)
    print("DRONE FORMATION CONTROL SIMULATION")
    print("="*60)
    print(f"Number of drones: {config.NUM_DRONES}")
    print(f"Formation distance: {config.FORMATION_DISTANCE}m")
    print(f"Simulation duration: {config.DEFAULT_DURATION_SEC}s")
    print(f"Control frequency: {config.DEFAULT_CONTROL_FREQ_HZ} Hz")
    print(f"GUI enabled: {config.DEFAULT_GUI}")
    print(f"Obstacles enabled: {config.DEFAULT_OBSTACLES}")
    print("="*60 + "\n")

    # Create and run simulation
    simulation = DroneFormationSimulation(config)
    simulation.run()


if __name__ == "__main__":
    main()
