import random
import numpy as np
import matplotlib.pyplot as plt

def poisson_branching_random_walk(n_steps=20, lambda_branch=0.3):
    walks = [[0 + 0j]]  # Start with one walk at origin
    
    for _ in range(n_steps):
        new_walks = []
        for walk in walks:
            z = walk[-1]  # Current position
            
            # Take a normal step
            dtheta = random.uniform(-np.pi, np.pi) * 0.8
            r = random.uniform(0.1, 1)
            dz = r * np.exp(1j * dtheta)
            new_pos = z + dz
            walk.append(new_pos)
            
            # Poisson-distributed number of branches
            n_branches = np.random.poisson(lambda_branch)
            for _ in range(n_branches):
                dtheta_b = random.uniform(-np.pi, np.pi) * 0.8
                r_b = random.uniform(0.1, 1)
                dz_b = r_b * np.exp(1j * dtheta_b)
                branch_walk = walk[:-1] + [z + dz_b]
                new_walks.append(branch_walk)
        
        walks.extend(new_walks)
    
    return walks

# Run simulation
walks = poisson_branching_random_walk(n_steps=20, lambda_branch=0.3)

# Plotting
plt.figure(figsize=(8, 8))
for walk in walks:
    x, y = np.real(walk), np.imag(walk)
    plt.plot(x, y, 'o-')

plt.title("Poisson Branching 2D Random Walk")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid(True)
plt.show()
