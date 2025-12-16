import random
import math
import matplotlib.pyplot as plt
import numpy as np

def random_walk2(n):
	r, theta = 0, 0
	for i in range(n):
		dtheta = random.uniform(0, 2 * math.pi)
		r = random.uniform(0.1,1)
		theta += dtheta
		theta = theta % (2 * math.pi)
	print (r, theta)
	return(r, theta)	


distances = []

for i in range(25):
	walk = random_walk2(10)
	r, theta = walk
	x = r * math.cos(theta)
	y = r * math.sin(theta)
	dist = math.sqrt(x**2 + y**2)
	print((x,y), "Distance = ", dist)
	distances.append(dist)