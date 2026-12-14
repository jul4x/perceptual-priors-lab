# Perceptual Priors Lab

## Overview

An independent research project exploring Bayesian models of visual speed perception, with a particular interest in the inference of perceptual priors and sensory uncertainty.

## Preliminary research question

Under which conditions does sensory noise misspecification bias inferred individual or group differences in perceptual priors in Bayesian speed perception models?

This research question remains provisional and subject to further literature review.

## Objectives

- Implement and validate a baseline Bayesian observer model.
- Investigate alternative specifications of sensory noise.
- Simulate perceptual estimates and behavioural responses.
- Assess parameter recovery and identifiability.
- Investigate how model misspecification affects the inference of perceptual priors.

## Current status

The project is currently in its initial development phase.

- [x] Half-Gaussian prior implementation
- [x] Mathematical and numerical verification
- [x] Comparison against SciPy
- [x] Manual mutation testing
- [x] Prior visualisation
- [ ] Sensory likelihood
- [ ] Posterior distribution
- [ ] Perceptual estimation
- [ ] Behavioural simulations
- [ ] Parameter recovery
- [ ] Model misspecification analysis

The half-Gaussian prior is a provisional modelling assumption rather than an empirically validated representation of human visual perception.

## Prior visualisation

![Half-Gaussian prior](figures/half_gaussian_prior.png)

## Environment

The project uses Python 3.12, NumPy, SciPy, Matplotlib and pytest.

## Running tests

From the repository root:

```bash
python -m pytest -v
```

## Reproducibility

Research decisions, mathematical derivations, numerical issues and validation procedures are documented in [LOG.md](LOG.md).

## Author

Julie Chasseriaud — Cognitive Engineering student, Bordeaux INP (ENSC), with a background in cognitive neuropsychology.

## License

See [LICENSE](LICENSE).