# NumPy (Numerical Python) is a powerful python library used for:
# Fast mathematical computation on large datasets
# Matrix and Linear Algebra operations
# Statistical and random number operations
# Fourier Transfrom, broadcatsing and vectorizations
# NumPy heavily used in Data science, AI/ML, scientific computing, and digial signal processing


# ***** Hard and Realistic Example *****
# Let's simulate a physics-like problem using NumPy
# We have 1,000 particles moving in 3D space. Each particle has a velocity and we want to compute their 
# total kinetic energy and find which one moves the fast.

import numpy as np

# number of particles
n = 100

# Random mass of each particle (in Kg)
mass = np.random.uniform(0.1, 5.0, n)

# Random Velocity in 3D (Vx, Vy, Vz) for each particle (m/s)
velocity = np.random.uniform(-10,10, (n,3))

# Compute the magnitude of the velocity (speed)
speed = np.linalg.norm(velocity, axis=1)

# Compute Kinetic Energy (KE = 1/2 mv^2)
kinetic_energy = 0.5 * mass * speed**2

# Find the particle with maximum kinetic energy
max_index = np.argmax(kinetic_energy)

print(f"Total Kinetic Energy = {kinetic_energy.sum():.2f} J")
print(f"Fastest particle index = {max_index}")
print(f"Mass = {mass[max_index]:.2f} kg, Speed = {speed[max_index]:.2f} m/s, KE = {kinetic_energy[max_index]:.2f} J")