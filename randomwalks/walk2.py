import random
import math

def particle_walk(n):
	r, theta = 0, 0
	for i in range(n):
		dr = random.uniform(0.1, 1) 
		dtheta = random.uniform(0, 2 * math.pi)
		r += dr
		theta += dtheta
	print(r, theta)

