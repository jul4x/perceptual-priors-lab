import numpy as np


def half_gaussian_prior(v, sigma_prior):
    """Evaluate the half-Gaussian prior density."""

    if sigma_prior <= 0:
        raise ValueError("sigma_prior must be strictly positive")
    
    v = np.asarray(v, dtype=float)

    normalisation = np.sqrt(2) / (sigma_prior * np.sqrt(np.pi))

    exponential = np.exp(-v**2 / (2 * sigma_prior**2))

    density = normalisation * exponential

    return np.where(v >=0, density, 0.0)
