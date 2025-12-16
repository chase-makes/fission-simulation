import random
import numpy as np 
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt

def random_walk(n_steps, lambda_neutrons, p_fission, p_absorption, radius_boundary):

	neutron_count 	 = 1	#initialization
	fission_count 	 = 0
	absorption_count = 0
	escape_count 	 = 0
	walks = [[0 + 0j]]
	active_walks = [True]
	k_eff_values = []

	for step in range(n_steps):
		new_walks = []
		new_active_flags = []
		total_neutrons_in_step = 0
		neutron_gains = 0
		neutron_losses = 0

		for walk, is_active in zip(walks, active_walks):
			if not is_active:
				continue

			z = walk[-1]
			dtheta = random.uniform(-np.pi, np.pi) * 0.8
			r = random.uniform(0.1,1)
			dz = r * np.exp(1j * dtheta)

			new = z + dz

			if abs(new) > radius_boundary:
				is_active = False
				escape_count += 1
				continue

			walk.append(new)
			total_neutrons_in_step += 1 #only count neutrons after we have checked boundary conditions

			if random.random() < p_fission: #random btwn 0.000-1.000
				fission_count += 1

				n_new_neutrons = np.random.poisson(lambda_neutrons)
				neutron_gains += n_new_neutrons
				neutron_count += n_new_neutrons

				for _ in range(n_new_neutrons): #set each new neturon on random walk
					dtheta_n = random.uniform(-np.pi,np.pi) * 0.8
					r_n = random.uniform(0.1,1)
					dz_n = r_n * np.exp(1j * dtheta_n)
					new_walk = walk[:-1] + [z + dz_n]

					if abs(new_walk[-1]) > radius_boundary:
						new_active_flags.append(False)
						escape_count += 1
					else: 
						new_active_flags.append(True)

					new_walks.append(new_walk)

			if random.random() < p_absorption: #optional absorption for higher accurary
				is_active = False
				absorption_count += 1

		walks.extend(new_walks)
		active_walks.extend(new_active_flags)

		if total_neutrons_in_step > 0: 
			neutron_losses = absorption_count + escape_count
			if neutron_losses > 0:
				k_eff = neutron_gains / neutron_losses
			else:
				k_eff = 0
			k_eff_values.append(k_eff)

	return neutron_count, k_eff_values

def monte_carlo_sim(n_sims, n_steps, lambda_neutrons, p_fission, p_absorption, radius_boundary):
	critical_count = 0
	all_k_eff = []

	for i in range(n_sims):
		neutron_count, k_eff_values = random_walk(n_steps, lambda_neutrons, p_fission, p_absorption, radius_boundary)

		if k_eff_values and k_eff_values[-1] >= 1: 
			critical_count += 1 

		all_k_eff.append(k_eff_values)
		
	max_steps = max(len(k_eff) for k_eff in all_k_eff)

	for i in range(len(all_k_eff)):
		all_k_eff[i] = all_k_eff[i] + [0] * (max_steps - len(all_k_eff[i]))

	all_k_eff = np.array(all_k_eff)
	
	critical_percent = (critical_count / n_sims) * 100

	return critical_percent, all_k_eff

n_sims = 1000
n_steps = 60
lambda_neutrons = 2.4  #2.4 for U-235, 2.88 for P-238
p_fission = 0.05		#from data
p_absorption = 0.01
radius_boundary = 20.0


print(f"=== SIMULATION INPUTS ===")
print(f"Number of simulations          : {n_sims}")
print(f"Steps per simulation           : {n_steps}")
print(f"Lambda (neutrons per fission)  : {lambda_neutrons}")
print(f"Fission probability (p_f)      : {p_fission}")
print(f"Absorption probability (p_a))  : {p_absorption}")
print(f"Boundary radius                : {radius_boundary}")
print()	

#run sim
critical_percent, all_k_eff = monte_carlo_sim(n_sims,  n_steps, lambda_neutrons, p_fission, p_absorption, radius_boundary)

print(f"Result: {critical_percent:.2f}% of simulations produced a sustained chain reaction\n")

plt.figure(figsize=(10,6))
plt.plot(np.arange(n_steps), np.mean(all_k_eff, axis=0), label="Average k_eff At Each Time Step")
plt.axhline(1, color='red', linestyle='--', label="Critical at 1")
plt.xlabel("Time Steps")
plt.ylabel("Average k_eff")
plt.grid(True)
#plt.savefig("sim.png", dpi=300)
plt.show()
