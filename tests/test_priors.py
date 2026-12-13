import numpy as np
import pytest
from scipy.integrate import quad

from perceptual_priors.priors import half_gaussian_prior


def test_negative_speed():
    result = half_gaussian_prior([-3, -2, -1], 2)
    assert np.all(result == 0)


def test_non_negative_density():
    v = np.linspace(-10, 10, 1000)
    result = half_gaussian_prior(v, 2)
    assert np.all(result >= 0)


def test_normalization():
    integral, error = quad(
        lambda v: half_gaussian_prior(v, 2),
        0,
        np.inf
    )

    assert np.isclose(integral, 1.0)
