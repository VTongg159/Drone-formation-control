"""
Custom trajectory example - Demonstrates different trajectory patterns
"""
import sys
import numpy as np
sys.path.append('..')

from config.config import Config
from core.trajectory_generator import TrajectoryGenerator
import matplotlib.pyplot as plt


def visualize_trajectories():
    """Visualize different trajectory patterns"""
    
    traj_gen = TrajectoryGenerator()
    
    # Time array
    time_points = np.linspace(0, 60, 600)
    
    # Compute trajectories
    circular = np.array([traj_gen.compute_circular_path(t, radius=2.0) for t in time_points])
    figure8 = np.array([traj_gen.compute_figure8_path(t, scale=2.0) for t in time_points])
    spiral = np.array([traj_gen.compute_spiral_path(t, initial_radius=1.0, expansion_rate=0.05) 
                      for t in time_points])
    
    # Plot
    fig = plt.figure(figsize=(15, 5))
    
    # Circular
    ax1 = fig.add_subplot(131, projection='3d')
    ax1.plot(circular[:, 0], circular[:, 1], circular[:, 2], 'b-', linewidth=2)
    ax1.set_title('Circular Path')
    ax1.set_xlabel('X (m)')
    ax1.set_ylabel('Y (m)')
    ax1.set_zlabel('Z (m)')
    ax1.grid(True)
    
    # Figure-8
    ax2 = fig.add_subplot(132, projection='3d')
    ax2.plot(figure8[:, 0], figure8[:, 1], figure8[:, 2], 'r-', linewidth=2)
    ax2.set_title('Figure-8 Path')
    ax2.set_xlabel('X (m)')
    ax2.set_ylabel('Y (m)')
    ax2.set_zlabel('Z (m)')
    ax2.grid(True)
    
    # Spiral
    ax3 = fig.add_subplot(133, projection='3d')
    ax3.plot(spiral[:, 0], spiral[:, 1], spiral[:, 2], 'g-', linewidth=2)
    ax3.set_title('Spiral Path')
    ax3.set_xlabel('X (m)')
    ax3.set_ylabel('Y (m)')
    ax3.set_zlabel('Z (m)')
    ax3.grid(True)
    
    plt.tight_layout()
    plt.savefig('trajectories.png', dpi=300, bbox_inches='tight')
    print("Trajectories saved to 'trajectories.png'")
    plt.show()


def main():
    """Main function"""
    
    print("\n" + "="*60)
    print("CUSTOM TRAJECTORY EXAMPLE")
    print("="*60)
    print("Visualizing different trajectory patterns...")
    print("="*60 + "\n")
    
    visualize_trajectories()


if __name__ == "__main__":
    main()
