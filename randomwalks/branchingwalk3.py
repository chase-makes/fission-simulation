import random
import numpy as np
import matplotlib.pyplot as plt

def fission_random_walk(
    n_steps=10,
    lambda_branch=1.0,      # Mean number of neutrons per fission (e.g., U-235)
    p_fission=0.3,          # Probability that a neutron causes fission
    boundary_radius=5.0    # Circular boundary radius
):
    walks = [[0 + 0j]]  # Start with one neutron at origin
    active_walks = [True]  # Tracks whether a walk is still active (not escaped)

    for _ in range(n_steps):
        new_walks = []
        new_active_flags = []

        for walk, is_active in zip(walks, active_walks):
            if not is_active:
                continue  # Skip if walk has escaped

            z = walk[-1]  # Current neutron position

            # Take a random scattering step
            dtheta = random.uniform(-np.pi, np.pi) * 0.8
            r = random.uniform(0.1, 1)
            dz = r * np.exp(1j * dtheta)
            new_pos = z + dz

            # Check boundary condition
            if abs(new_pos) > boundary_radius:
                is_active = False  # Neutron has escaped
                walk.append(new_pos)
                continue

            walk.append(new_pos)

            # Fission decision
            if random.random() < p_fission:
                n_branches = np.random.poisson(lambda_branch)
                for _ in range(n_branches):
                    # Spawn new neutron from the same position
                    dtheta_b = random.uniform(-np.pi, np.pi) * 0.8
                    r_b = random.uniform(0.1, 1)
                    dz_b = r_b * np.exp(1j * dtheta_b)
                    branch_walk = walk[:-1] + [z + dz_b]
                    
                    # Check if new neutron is already outside
                    if abs(branch_walk[-1]) > boundary_radius:
                        new_active_flags.append(False)
                    else:
                        new_active_flags.append(True)

                    new_walks.append(branch_walk)

        walks.extend(new_walks)
        active_walks.extend(new_active_flags)

    return walks

# Parameters
walks = fission_random_walk(
    n_steps=10,
    lambda_branch=1.0,
    p_fission=0.3,
    boundary_radius=5
)

# Plotting
plt.figure(figsize=(8, 8))
for walk in walks:
    x, y = np.real(walk), np.imag(walk)
    plt.plot(x, y, 'o-')

circle = plt.Circle((0, 0), 10, color='r', fill=False, linestyle='--', label='Escape Boundary')
plt.gca().add_patch(circle)

plt.title("Fission-Based 2D Random Walk with Escape Boundary")
plt.xlabel("X")
plt.ylabel("Y")
plt.axis('equal')
plt.grid(True)
plt.legend()
plt.show()
