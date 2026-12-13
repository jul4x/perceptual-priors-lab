
# Research log

## 2026-09-21

**Context:** Starting a project on how prior expectations shape visual perception, and whether a person's priors can be recovered from their behaviour alone. Starting point: a Bayesian ideal observer for speed estimation, built around the slow-speed prior that explains why low-contrast stimuli look slower than they are (Weiss et al. 2002; Stocker & Simoncelli 2006).

**Goal for this week:** A working Bayesian observer for a speed estimation task, with tests that check its behaviour (estimates biased toward slow speeds, bias growing with sensory noise) and a figure of perceived vs true speed at high and low contrast.

**Open questions:**
- Which prior shape? Gaussian is easy to reason about, but empirical estimates look closer to a power law, which is harder to handle near zero.
- Grid-based posterior or analytical solution? A grid is more flexible if the prior changes later; an analytical form is easier to fit.
- With a prior truncated at zero, the posterior mean may overshoot the true speed at very slow speeds. Is that a real prediction or an artefact of the model?
- What tests would actually convince me the observer behaves correctly?

## 2026-11-24

**Status:** The repo contains only the licence, the .gitignore and this log. No code yet.

**Since last entry:** No work on the project between 21 September and today; other commitments took priority. The goal set on 21 September (working observer, tests and figure within a week) was not met.

**Target: end of phase 1 by 12 December**
- by 30 November: design questions settled; definition of "done" for phase 1 and the expected result of each behavioural test written here before any code; conda environment versioned.
- by 7 December: observer implemented, tests passing.
- by 12 December: figure of perceived vs true speed at high and low contrast; overshoot question resolved and written up here; short README stating where the project stands.

**Time budget:** 10 hours per week.

**Fallback:** If the observer isn't passing its tests by 10 December, I'll document where it stands and revise the plan rather than rush the remaining steps.

**Pending design questions:**
- What exactly should the figure plot: the estimate for a single measurement equal to the true speed ($m=v$), or the mean estimate over the measurement distribution $p(m\mid v)$? Do the two coincide, especially near zero?
- Is sensory noise that is constant in linear speed consistent with what is known about speed discrimination (Weber's law)? What did Stocker & Simoncelli (2006) assume?
- Still open from 21 September: prior shape (Gaussian vs power law), grid vs analytical posterior, overshoot at very slow speeds (probably linked to the first question), which tests would actually convince me.

## 2026-12-10

**Status:** The December 7 implementation milestone was not met. The December 10 fallback date has now been reached, and the observer does not yet have a passing test suite. I am therefore applying the fallback rule defined on November 24 rather than rushing to meet the December 12 target. Before setting a new deadline, I need to understand why the original schedule did not hold.

**Q1 — What should the perceived speed figure represent?**

The input to the Bayesian estimator is the internal measurement $m$, not the true stimulus speed $v$. In an experiment, I control the physical speed, but the internal measurement varies from one trial to another and cannot be observed directly.

If a participant is presented with the same stimulus several times, the quantity I can measure is their average response. Assuming unbiased response noise, this corresponds to $\mathbb{E}[\hat{v}(m)\mid v]$ in the model, rather than $\hat{v}(v)$.

The two quantities coincide when the estimator is affine and the sensory measurement is unbiased. This is the case with a Gaussian prior and a Gaussian likelihood on $\mathbb{R}$. However, this model allows negative estimates. While negative values would make sense for signed velocity, they do not make sense when estimating speed magnitude alone. Negative internal measurements are not necessarily a problem, provided that the resulting perceptual estimates are physically meaningful.

With a half-Gaussian prior, the posterior mean approaches zero for very negative measurements and approaches the linear Gaussian estimator for large positive measurements. The function appears convex. If strict convexity holds, Jensen's inequality implies that

$$
\mathbb{E}[\hat{v}(m)\mid v] > \hat{v}(v)
$$

whenever sensory noise is non-zero. I still need to establish this analytically.

**Decision:** The figure will plot

$$
\bar{v}(v,c)=\mathbb{E}[\hat{v}(m,c)\mid v,c]
$$

against true stimulus speed $v$, where $c$ denotes contrast. Contrast is introduced through the sensory standard deviation $\sigma_{\mathrm{sensory}}(c)$, which is assumed to increase as contrast decreases. Averaging over the measurement distribution makes more sense than evaluating the estimator at $m=v$, since it is closer to what I would actually measure in an experiment.

**Overshoot at very low speeds**

One aspect of the model that still bothers me is the predicted overestimation of very slow stimuli.

This seems to result from the combination of a non-negative speed distribution, Gaussian sensory noise and the choice of the posterior mean as the estimator. At $v=0$, the posterior mean is always positive, so the expected estimate must also be positive.

However, I need to distinguish two phenomena:

- An overestimation of the true stimulus speed.
- A higher perceived speed at low contrast than at high contrast.

Jensen's inequality does not establish the second phenomenon.

I came across Thompson, Brooks & Hammett (2006), who report that reducing contrast can increase perceived speed under certain stimulus conditions. I still need to read the full article and check the range of speeds and spatial frequencies used in their experiment.

Their speed matching task also raises a methodological question: a relative difference in perceived speed between two stimuli does not necessarily tell me whether either stimulus is perceived accurately in absolute terms.

For now, I believe in the mathematical validity of the overshoot under the assumptions of the model, but not yet in its psychophysical validity. I do not want to change the model simply to remove an unexpected result before understanding what produces it.

**Remaining questions:**

- Can I demonstrate the strict convexity of the posterior mean?
- Is constant Gaussian sensory noise in linear speed consistent with Weber's law?
- How did Stocker & Simoncelli (2006) model sensory uncertainty?
- Does the overshoot persist if I use the MAP estimator instead of the posterior mean?
- Do the experimental conditions in Thompson et al. (2006) overlap with the range in which my model predicts an overshoot or a reversal of the contrast effect?
- Which behavioural tests would allow me to distinguish an implementation error from a limitation of the model itself?

**Next steps:** Read Thompson et al. (2006), work through the convexity derivation, and address Q2 on sensory noise before starting the implementation. Review the initial time budget before setting a new deadline for Phase 1.

**Reference:** Thompson, P., Brooks, K., & Hammett, S. T. (2006). Speed can go up as well as down at low contrast: Implications for models of motion perception. *Vision Research*, 46(6–7), 782–786.

## 2026-12-13

### Scientific repositioning

A preliminary literature search revealed that the original research question has already been extensively investigated. In particular, Acerbi, Ma & Vijayakumar (2014) examined Bayesian model identifiability using speed perception as one of their case studies.

**Tentative direction:** Investigate the validity of individual and group-level comparisons of perceptual priors under sensory noise misspecification.

**Candidate research question:** Under which conditions does sensory noise misspecification bias inferred individual or group differences in perceptual priors in Bayesian speed perception models?

The novelty of this question has not been established. A detailed examination of Acerbi et al. (2014), including the supplementary material, is required before committing to this direction. In particular, it is necessary to distinguish identifiability under correct model specification from robustness under incorrect model specification.

The immediate objectives of Phase 1 remain unchanged.

### Technical progress

- Created the `perceptual-priors` Conda environment with Python 3.12.16.
- Installed NumPy, SciPy, Matplotlib, pytest and pip.
- Created the initial project structure.
- Implemented `half_gaussian_prior(v, sigma_prior)` in `perceptual_priors/priors.py`.
- Implemented and passed the first three unit tests.

### Modelling assumptions

A half-Gaussian prior was selected as a provisional baseline because of its mathematical simplicity and non-negative support.

- Speed is a continuous non-negative variable measured in deg/s.
- The prior is a zero-centred Gaussian truncated at zero and renormalised.
- `sigma_prior` denotes the standard deviation of the underlying Gaussian before truncation, rather than the standard deviation of the resulting half-Gaussian distribution.
- The implementation is designed to accept scalar and array-like inputs.
- Non-positive values of `sigma_prior` raise a `ValueError`.

The empirical validity of this prior shape has not been established.

### Numerical verification and debugging

The initial implementation was evaluated using:

    half_gaussian_prior([-2, -1, 0, 1, 2, 3], 2)

Initial output:

    [0.         0.         0.39894228 0.31069656 0.14676266 0.04204821]

Expected output, derived from the analytical half-Gaussian density:

    [0.         0.         0.39894228 0.35206533 0.24197072 0.12951760]

The discrepancy affected positive speeds, while the density at zero and the negative-speed branch were correct.

The incorrect values were consistent with an exponential denominator of 4 instead of 8 for `sigma_prior = 2`, while retaining the correct normalisation constant. However, the exact faulty source code was not preserved, so the precise implementation error cannot be established retrospectively.

After correction, the numerical output matched the expected values to the displayed precision.

For the hypothesised incorrect exponential, the integral of the density would be approximately 0.707107 instead of 1. The normalisation test should therefore detect this error. This has not yet been verified by deliberately reintroducing the suspected bug.

### Unit tests

The following tests passed:

| Test | Property | Result |
|---|---|---|
| `test_negative_speed` | Zero density for negative speeds | PASSED |
| `test_non_negative_density` | Non-negative density over the tested range | PASSED |
| `test_normalization` | Unit integral for sigma = 2 | PASSED |

**Result: 3 passed.**

### Current validation limitations

- Normalisation has only been tested for one parameter value.
- Scalar and array-like input consistency has not been tested.
- Invalid parameter handling has not been tested.
- The implementation has not been compared against an independent reference such as `scipy.stats.halfnorm`.
- The ability of the test suite to detect the hypothesised original bug has not been demonstrated experimentally.
- Passing these tests establishes some mathematical properties of the implementation, not its psychophysical validity.

### Additional methodological insight

The initial numerical verification used `sigma_prior = 2`, a parameter value at which several incorrect expressions for the exponential denominator coincide.

For example, both `2 * sigma_prior` and `sigma_prior**2` evaluate to 4 when `sigma_prior = 2`, whereas the correct expression, `2 * sigma_prior**2`, evaluates to 8.

Consequently, the initial numerical output is insufficient to identify the exact implementation error. Future tests should use parameter values that distinguish plausible incorrect implementations, rather than relying solely on convenient round numbers.

The next validation session will include:

- Parameterised normalisation tests across different orders of magnitude.
- Deliberate introduction of multiple candidate implementation errors to evaluate whether the test suite detects them (mutation testing).
- Comparison against an independent reference implementation.

Future debugging episodes should preserve the faulty expression, the observed output and the correction in the research log.

### Open scientific questions

- How much of the predicted overestimation of very low speeds results from the non-negative support rather than the slow-speed preference itself?
- Should sensory noise be modelled in linear or transformed speed space?
- How should sensory uncertainty depend on speed and contrast?
- Which forms of sensory noise misspecification have already been investigated?
- Which estimand would allow meaningful comparisons across different model specifications? (Central to the longer-term research project.)

### Next steps

1. Complete the prior docstring.
2. Parameterise the normalisation test across multiple prior widths.
3. Add tests for invalid parameters and scalar/array consistency.
4. Compare the implementation against `scipy.stats.halfnorm`.
5. Test whether the suite detects the hypothesised exponential error.
6. Generate a first figure illustrating the effect of prior width.
7. Read Acerbi et al. (2014), including the supplementary material.
8. Return to Q2 concerning sensory noise before implementing the likelihood.

**Status:** Phase 1 is in progress. The prior has been implemented and partially validated. The likelihood and Bayesian observer have not yet been implemented.