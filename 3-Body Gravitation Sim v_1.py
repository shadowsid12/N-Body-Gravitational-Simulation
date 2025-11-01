# 2D N-Body Gravity Simulation - Inline in Jupyter Notebook
"""
    The code simulates a 3-body gravity system in a 3D space using VPython for visualization.
    :return: The code snippet provided is a 2D N-Body Gravity Simulation implemented inline in a Jupyter
    Notebook using VPython library. It simulates the gravitational interaction between three particles
    in a 3D space.
"""
# Install VPython if not installed: !pip install vpython

import warnings

warnings.filterwarnings("ignore", category=UserWarning, module='vpython')

from vpython import sphere, vector, color, rate, mag, canvas
import random as rand

# ---------------------------
# Create VPython Canvas for inline display
# ---------------------------
scene = canvas(title='3D 3-Body Gravity Simulation',
               width=1200, height=800,
               center=vector(0, 0, 0),
               background=color.black
               )

# ---------------------------
# Simulation Parameters
# ---------------------------
N = 3  # number of particles
G = 8  # gravitational constant (scaled)
dt = 0.01  # time step
steps = 5000  # total simulation steps

# ---------------------------
# Particle properties
# ---------------------------
def random_pos():
    x = rand.randint(-5, 5)
    y = rand.randint(-5, 5)
    z = rand.randint(-5, 5)
    return x, y, z

def random_vel():
    x = rand.randint(-2, 2)
    y = rand.randint(-2, 2)
    z = rand.randint(-2, 2)
    return x, y, z

def random_mass():
    m = rand.randint(80, 100)
    return float(m / 10)

# The code snippet below is unpacking tuples returned by the functions `random_pos()`,
# `random_vel()`, and `random_mass()` when creating vectors for positions, velocities, and masses of
# the particles in the simulation.
positions = [vector(*random_pos()), vector(*random_pos()), vector(*random_pos())]
velocities = [vector(*random_vel()), vector(*random_vel()), vector(*random_vel())]
masses = [random_mass(), random_mass(), random_mass()]

# ---------------------------
# Create VPython spheres in the canvas
# ---------------------------
particles = []
colors_list = [color.red, color.green, color.blue]

# This part of the code is creating VPython spheres in the canvas for each particle in the
# simulation.

for i in range(N):
    p = sphere(pos=positions[i],
               radius=0.1,
               color=colors_list[i],
               make_trail=True,
               trail_type="curve",
               retain=150,  # limit trail length for performance
               canvas=scene)
    particles.append(p)


# Simulation Loop

# This part of the code is the main simulation loop where the dynamics of the 3-body system
# are calculated and updated for each time step.
for step in range(steps):
    rate(100)  # controls animation speed (frames/sec)
    
    # Compute forces
    forces = [vector(0, 0, 0) for p in range(N)]
    for i in range(N):
        for j in range(i + 1, N):
            r_vec = particles[j].pos - particles[i].pos
            r_mag = mag(r_vec)
            if r_mag == 0:
                continue
            F = G * masses[i] * masses[j] / r_mag ** 2 * r_vec.norm()
            forces[i] += F
            forces[j] -= F  # Newton's 3rd law
    
    # Update velocities and positions
    for i in range(N):
        velocities[i] += forces[i] / masses[i] * dt
        particles[i].pos += velocities[i] * dt

