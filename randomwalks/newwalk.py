import sys
print("Python executable:", sys.executable)
print("sys.path:", sys.path)
import random
import numpy as np
import matplotlib.pyplot as plt

def random_walk2(n):
    r, theta = 0, 0
    z = 0 + 0j  # List to store positions for plotting
    zs = np.zeros(n,dtype=complex)
    for i in range(n):
        dtheta = random.uniform(-np.pi, np.pi)*0.8
        
        r = random.uniform(0.1, 1)  
        
        theta += dtheta
        theta = theta % (2 * np.pi) 
        
        dz = r * np.exp(1j*theta)
        print(i,dz)
        z += dz
        
        zs[i] = z
    
    return zs

n_steps = 20
z = random_walk2(n_steps)
x, y = z.real, z.imag 
print(z)

plt.figure(figsize=(8, 8))
#plt.xlim(-1, 1)
#plt.ylim(-1, 1)
plt.plot(x,y,'bo-')
#for i in range(1, len(x)):
 #   plt.plot(x[:i+1], y[:i+1], color='blue', marker='o')
 #   plt.pause(0.2) 

plt.title("Particle Random Walk, 2D")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid(True)
plt.show()

#make step size equal
#model straightline neutron path with collision 
