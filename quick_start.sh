#!/bin/bash
# Quick start script for Drone Formation Control

echo "=========================================="
echo "Drone Formation Control - Quick Start"
echo "=========================================="
echo ""

# Check Python version
echo "Checking Python version..."
python3 --version

# Create virtual environment
echo ""
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo ""
echo "Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo ""
echo "Installing requirements..."
pip install -r requirements.txt

# Install gym-pybullet-drones
echo ""
echo "Installing gym-pybullet-drones..."
if [ ! -d "gym-pybullet-drones" ]; then
    git clone https://github.com/utiasDSL/gym-pybullet-drones.git
fi
cd gym-pybullet-drones
pip install -e .
cd ..

# Create necessary directories
echo ""
echo "Creating directories..."
mkdir -p results
mkdir -p examples
mkdir -p tests

# Create .env file if not exists
if [ ! -f ".env" ]; then
    echo ""
    echo "Creating .env file..."
    cp .env.example .env
    echo "Please edit .env file to add your GENAI_API_KEY"
fi

# Run tests
echo ""
echo "Running tests..."
python -m pytest tests/ -v

echo ""
echo "=========================================="
echo "Setup completed successfully!"
echo "=========================================="
echo ""
echo "To run the simulation:"
echo "  python main.py"
echo ""
echo "To run with custom parameters:"
echo "  python main.py --duration_sec 60 --gui True"
echo ""
echo "To see all options:"
echo "  python main.py --help"
echo ""
