import numpy as np
import matplotlib.pyplot as plt

def solve_diffusion_equation_slab(D, Sigma_a, Sigma_f, nu, L, n_points):
    # Discretize the length of the slab
    x = np.linspace(0, L, n_points)
    dx = x[1] - x[0]
    
    # Create a matrix to store the neutron flux values
    phi = np.zeros(n_points)
    
    # Coefficient matrix for finite-difference method
    A = np.zeros((n_points, n_points))  # Coefficient matrix
    B = np.zeros(n_points)  # Right-hand side (source terms)

    # Fill the matrix with finite-difference terms for slab geometry
    for i in range(1, n_points - 1):
        A[i, i-1] = 1 / (dx**2)
        A[i, i] = -2 / (dx**2) - (Sigma_a - nu * Sigma_f) / D
        A[i, i+1] = 1 / (dx**2)
        
    # Boundary conditions (no flux at the boundaries)
    A[0, 0] = 1  # Left boundary condition (no flux)
    A[-1, -1] = 1  # Right boundary condition (no flux)
    
    # Solve the system of linear equations A * phi = B
    phi = np.linalg.solve(A, B)

    return x, phi

# Example parameters for slab geometry
D = 1.0           # Diffusion coefficient
Sigma_a = 0.1     # Absorption cross-section
Sigma_f = 0.2     # Fission cross-section
nu = 2.4          # Neutron generation factor
L = 10.0          # Slab length (cm)
n_points = 100    # Number of points in the discretization

# Solve the diffusion equation for slab geometry
x, phi = solve_diffusion_equation_slab(D, Sigma_a, Sigma_f, nu, L, n_points)

# Plot the neutron flux distribution for slab geometry
plt.plot(x, phi)
plt.xlabel('Position (cm)')
plt.ylabel('Neutron Flux')
plt.title('Neutron Flux Distribution in Slab Geometry')
plt.show()
