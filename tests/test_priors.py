import numpy as np
import pytest
from scipy.integrate import quad
from scipy.stats import halfnorm

from perceptual_priors.priors import half_gaussian_prior


def test_negative_speed():
    result = half_gaussian_prior([-3, -2, -1], 2)
    assert np.all(result == 0)


def test_non_negative_density():
    v = np.linspace(-10, 10, 1000)
    result = half_gaussian_prior(v, 2)
    assert np.all(result >= 0)

@pytest.mark.parametrize("sigma_prior", [0.1, 0.7, 1.0, 2.0, 3.7, 10.0])
def test_normalization(sigma_prior):
    integral, error = quad(
        lambda v: half_gaussian_prior(v, sigma_prior),
        0,
        np.inf
    )

    assert np.isclose(integral, 1.0)

@pytest.mark.parametrize(
    "sigma_prior",
    [-10, -1, -0.1, 0, np.nan, np.inf, -np.inf]
)
def test_invalid_sigma(sigma_prior):
    with pytest.raises(ValueError):
        half_gaussian_prior(3, sigma_prior)

def test_scalar_array_consistency():
    scalar_result = half_gaussian_prior(2, 1)

    array_result = half_gaussian_prior([1, 2, 3], 1)

    assert np.isclose(scalar_result, array_result[1])

def test_mode_at_zero():
    v = np.linspace(0, 10, 1000)
    result = half_gaussian_prior(v, 2)

    assert np.isclose(result[0], np.max(result))

def test_decreasing_density():
    v = np.linspace(0, 10, 1000)
    result = half_gaussian_prior(v, 2)

    differences = np.diff(result)

    assert np.all(differences <= 0)

@pytest.mark.parametrize("sigma_prior", [0.1, 0.7, 1.0, 2.0, 3.7, 10.0])
def test_reference_values(sigma_prior):
    v = np.sort(np.append(np.linspace(-10, 50, 1000), 0.0))

    result = half_gaussian_prior(v, sigma_prior)
    expected = halfnorm.pdf(v, scale=sigma_prior)

    np.testing.assert_allclose(
        result,
        expected,
        rtol=1e-7,
        atol=np.finfo(float).tiny
    )

@pytest.mark.parametrize(
    "v",
    [
        np.nan,
        np.inf,
        -np.inf,
        [1.0, np.nan],
        [1.0, np.inf],
        [1.0, -np.inf]
    ]
)
def test_non_finite_speed(v):
    with pytest.raises(ValueError):
        half_gaussian_prior(v, 2)