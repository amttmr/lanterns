from math import exp
mu, log_var, noise = 2.0, 0.0, -0.5
z = mu + exp(log_var/2) * noise
kl = (mu**2 + exp(log_var) - 1 - log_var)/2
print(z, kl)
