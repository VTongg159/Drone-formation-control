# Drone Formation Control

A sophisticated multi-drone formation control system implementing leader-follower patterns, Reynolds flocking behavior, and AI-powered formation detection using Google's Gemini API.

## Features

-**Leader-Follower Control**: Autonomous leader with following drones maintaining formation
-**Flocking Behavior**: Reynolds boids model (separation, alignment, cohesion)
- **Multiple Formations**: Line, square, and triangle formations
-**AI-Powered**: Natural language formation commands via Gemini API
-**Obstacle Avoidance**: Dynamic collision avoidance using potential fields
- **Trajectory Generation**: Complex paths (circular, figure-8, spiral)
- **Visualization**: Real-time 3D simulation and trajectory plotting

## Project Structure

```
drone_formation_control/
├── config/              # Configuration parameters
├── core/                # Core algorithms
│   ├── formation_planner.py
│   ├── flocking_controller.py
│   ├── trajectory_generator.py
│   └── obstacle_manager.py
├── environment/         # Simulation environment
├── utils/               # Utilities (Gemini API)
├── simulation/          # Main simulator
├── examples/            # Usage examples
└── tests/               # Unit tests
```

## Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/drone_formation_control.git
cd drone_formation_control
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Install gym-pybullet-drones**
```bash
git clone https://github.com/utiasDSL/gym-pybullet-drones.git
cd gym-pybullet-drones
pip install -e .
cd ..
```

4. **Set up Gemini API (Optional)**
```bash
export GENAI_API_KEY="your_api_key_here"
```

## Quick Start

### Basic Usage

```bash
python main.py
```

### With Custom Parameters

```bash
python main.py --gui True --duration_sec 60 --obstacles True
```

### Command Line Options

```
--gui                    Enable/disable GUI (default: True)
--duration_sec          Simulation duration (default: 90)
--obstacles             Enable/disable obstacles (default: True)
--num_drones            Number of drones (default: 4)
--control_freq_hz       Control frequency (default: 48)
--plot                  Plot results after simulation (default: True)
```

## Usage Examples

### Example 1: Basic Formation

```python
from config.config import Config
from simulation.simulator import DroneFormationSimulation

config = Config()
config.DEFAULT_DURATION_SEC = 60
config.NUM_DRONES = 4

simulation = DroneFormationSimulation(config)
simulation.run()
```

### Example 2: Custom Trajectory

```python
from core.trajectory_generator import TrajectoryGenerator

traj_gen = TrajectoryGenerator()

# Circular path
target = traj_gen.compute_circular_path(t=10.0, radius=3.0)

# Figure-8 path
target = traj_gen.compute_figure8_path(t=20.0, scale=2.5)

# Spiral path
target = traj_gen.compute_spiral_path(t=30.0, expansion_rate=0.1)
```

### Example 3: Formation Detection

```python
from core.formation_planner import FormationPlanner

planner = FormationPlanner(use_llm=True)

# Natural language command
command = "form a square with 2 meter spacing"
formation = planner.detect_formation(command)
offsets = planner.compute_offsets(formation, distance=2.0)

print(f"Detected formation: {formation}")
print(f"Position offsets:\n{offsets}")
```

## Configuration

Edit `config/config.py` to customize:

- **Formation parameters**: Distance, change interval
- **Control gains**: Leader, formation, avoidance
- **Flocking weights**: Separation, alignment, cohesion
- **Simulation settings**: Frequencies, duration, GUI

## API Integration

### Gemini API Setup

1. Get API key from [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Set environment variable:
```bash
export GENAI_API_KEY="your_api_key_here"
```

3. The system will automatically use AI-powered formation detection

Without API key, the system falls back to keyword-based detection.

## Architecture

### Core Components

1. **FormationPlanner**: Detects formations from natural language and computes drone offsets
2. **FlockingController**: Implements Reynolds boids algorithm for swarm behavior
3. **TrajectoryGenerator**: Generates complex leader trajectories
4. **ObstacleManager**: Handles collision avoidance using potential fields
5. **DroneEnvironment**: Wraps PyBullet simulation environment

### Control Flow

```
User Command → Formation Detection → Offset Computation
                                           ↓
Leader Trajectory ← ← ← ← ← ← ← ← Trajectory Generator
       ↓
Formation Control + Flocking + Obstacle Avoidance
       ↓
PyBullet Simulation → Visualization
```

## Algorithms

### 1. Leader-Follower Control
- Leader follows predefined trajectory
- Followers maintain formation relative to leader
- Proportional control for position tracking

### 2. Reynolds Flocking
- **Separation**: Avoid crowding neighbors
- **Alignment**: Match velocity with neighbors
- **Cohesion**: Move toward group center

### 3. Obstacle Avoidance
- Artificial potential field method
- Inverse square repulsion force
- Clamped maximum repulsion

## Results

Simulation generates:
- Real-time 3D visualization
- CSV logs of drone states
- Trajectory plots (if plotting enabled)

Results saved in `results/` folder.

## Testing

Run unit tests:
```bash
python -m pytest tests/
```

Test specific module:
```bash
python -m pytest tests/test_formation.py
```

## Troubleshooting

### Common Issues

**Issue**: `GENAI_API_KEY not set`
- Solution: Set environment variable or use fallback mode

**Issue**: PyBullet crashes
- Solution: Update graphics drivers or run in headless mode with `--gui False`

**Issue**: Drones collide
- Solution: Increase `AVOID_RADIUS` or `W_SEPARATION` in config

## Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## License

MIT License - see LICENSE file for details

## Citation

If you use this code in your research, please cite:

```bibtex
@software{drone_formation_control,
  title={Drone Formation Control with Flocking Behavior},
  author={Your Name},
  year={2025},
  url={https://github.com/yourusername/drone_formation_control}
}
```

## Acknowledgments

- [gym-pybullet-drones](https://github.com/utiasDSL/gym-pybullet-drones) for simulation environment
- Reynolds flocking algorithm
- Google Gemini API for natural language processing

## Contact

For questions or issues, please open a GitHub issue or contact [your email].
