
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
