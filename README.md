# 3D N-Body Gravity Simulation

A Python implementation of gravitational N-body simulation using **VPython** for 3D visualization

## Features

- **3D Visualization**: Real-time particle simulation with VPython
- **Gravitational Physics**: Accurate Newtonian gravity calculations
- **Trail Visualization**: Particle trails to visualize orbits and paths
- **Configurable Parameters**: Adjustable simulation parameters
- **Jupyter-Compatible**: Designed for inline display in notebooks

## Current Implementation

### 3-Body System
The current version simulates a **3-body gravitational system** with the following characteristics:
- Three particles with random initial positions, velocities, and masses
- Newtonian gravitational forces between all pairs of particles
- Real-time 3D visualization with colored trails
- Configurable simulation parameters

### Physics Model
The simulation uses Newton's law of universal gravitation $F = \frac{Gm_{1}m_{2}}{r^2} \cdot \hat{r}$:

```python
F = G * m1 * m2 / r^2 * r_hat
```