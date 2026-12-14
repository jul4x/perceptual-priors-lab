import numpy as np
import matplotlib.pyplot as plt

from perceptual_priors.priors import half_gaussian_prior


v = np.linspace(0, 20, 1000)
sigma_values = [1, 2, 4, 8]

fig, ax = plt.subplots(figsize=(7, 4.5))

for sigma in sigma_values:
    density = half_gaussian_prior(v, sigma)
    ax.plot(v, density, label=f"$\\sigma_p$ = {sigma}")

ax.set_xlabel("Speed (deg/s)")
ax.set_ylabel("Prior density (s/deg)")
ax.set_title("Half-Gaussian prior over visual speed")
ax.legend(frameon=False)

fig.tight_layout()
fig.savefig("figures/half_gaussian_prior.pdf")
fig.savefig("figures/half_gaussian_prior.png", dpi=300)

plt.show()