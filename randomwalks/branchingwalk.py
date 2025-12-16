import random
import numpy as np
import matplotlib.pyplot as plt

def continuous_fission_random_walk(
    n_steps=80,            # Total steps for each neutron
    lambda_branch=2.4,      # Mean number of neutrons per fission
    p_fission=0.05,         # Probability of fission per step (realistic)
    boundary_radius=10.0    # Circular boundary radius
):
    walks = [[0 + 0j]]  # Start with one neutron at the center (origin)
    active_walks = [True]  # Track whether the walk is still active (not escaped)

    for _ in range(n_steps):
        new_walks = []
        new_active_flags = []

        for walk, is_active in zip(walks, active_walks):
            if not is_active:
                continue  # Skip if walk has escaped

            z = walk[-1]  # Current neutron position

            # Take a random scattering step
            dtheta = random.uniform(-np.pi, np.pi) * 0.8  # Random angle in range [-π, π]
            r = random.uniform(0.1, 1)  # Step size between 0.1 and 1
            dz = r * np.exp(1j * dtheta)  # Step in polar coordinates
            new_pos = z + dz

            # Check boundary condition: if it escapes, stop adding to the walk
            if abs(new_pos) > boundary_radius:
                is_active = False  # Neutron has escaped
                continue  # Do not record further positions for this neutron

            walk.append(new_pos)  # Record the new position for plotting

            # Fission decision: Probabilistically cause fission
            if random.random() < p_fission:
                n_branches = np.random.poisson(lambda_branch)
                for _ in range(n_branches):
                    # Spawn new neutron from the same position
                    dtheta_b = random.uniform(-np.pi, np.pi) * 0.8  # Random angle for branch
                    r_b = random.uniform(0.1, 1)  # Step size for branch
                    dz_b = r_b * np.exp(1j * dtheta_b)
                    branch_walk = walk[:-1] + [z + dz_b]

                    # Check if new neutron is already outside the boundary
                    if abs(branch_walk[-1]) > boundary_radius:
                        new_active_flags.append(False)
                    else:
                        new_active_flags.append(True)

                    new_walks.append(branch_walk)

        walks.extend(new_walks)
        active_walks.extend(new_active_flags)

    return walks

# Parameters for quick testing
walks = continuous_fission_random_walk(
    n_steps=80,
    lambda_branch=2.4,
    p_fission=0.05,
    boundary_radius=10
)

# Plotting
plt.figure(figsize=(8, 8))
for walk in walks:
    # Only plot walks that haven't escaped
    if abs(walk[-1]) <= 10:
        x, y = np.real(walk), np.imag(walk)
        plt.plot(x, y, 'o-')

# Circle boundary
circle = plt.Circle((0, 0), 10, color='r', fill=False, linestyle='--', label='Escape Boundary')
plt.gca().add_patch(circle)

plt.title("Continuous Fission-Based 2D Random Walk with Escape Boundary")
plt.xlabel("X")
plt.ylabel("Y")
plt.axis('equal')
plt.grid(True)
plt.legend()
plt.show()

