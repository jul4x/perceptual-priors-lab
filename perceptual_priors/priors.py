import numpy as np


def half_gaussian_prior(v, sigma_prior):
    """
    Evaluate the probability density of a half-Gaussian prior.

    Parameters
    ----------
    v : float or array-like
        Candidate physical speeds in degrees per second (deg/s).
    sigma_prior : float
        Standard deviation of the underlying zero-centred Gaussian
        distribution before truncation, in deg/s. Must be positive.

    Returns
    -------
    density : numpy.ndarray
        Prior density evaluated at each input speed.
        Density is zero for negative speeds.

    Raises
    ------
    ValueError
        If sigma_prior is non-finite or non-positive,
        or if any input speed is non-finite.

    Notes
    -----
    The half-Gaussian prior is a provisional modelling assumption.
    Its empirical validity for human speed perception remains
    to be established.
    
    Non-finite speeds are explicitly rejected to detect
    invalid inputs from upstream computations, even though
    the mathematical density tends to zero at infinity.
    """

    if not np.isfinite(sigma_prior) or sigma_prior <= 0:
        raise ValueError("sigma_prior must be finite and strictly positive")
    
    v = np.asarray(v, dtype=float)

    if not np.all(np.isfinite(v)):
        raise ValueError("Speeds must be finite")

    normalisation = np.sqrt(2) / (sigma_prior * np.sqrt(np.pi))

    exponential = np.exp(-v**2 / (2 * sigma_prior**2))

    density = normalisation * exponential

    return np.where(v >=0, density, 0.0)
