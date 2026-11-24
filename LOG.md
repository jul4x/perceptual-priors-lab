# Research log

## 2026-09-21

**Context:** Starting a project on how prior expectations shape visual perception, and whether a person's priors can be recovered from their behaviour alone. Starting point: a Bayesian ideal observer for speed estimation, built around the slow-speed prior that explains why low-contrast stimuli look slower than they are (Weiss et al. 2002; Stocker & Simoncelli 2006).

**Goal for this week:** A working Bayesian observer for a speed estimation task, with tests that check its behaviour (estimates biased toward slow speeds, bias growing with sensory noise) and a figure of perceived vs true speed at high and low contrast.

**Open questions:**
- Which prior shape? Gaussian is easy to reason about, but empirical estimates look closer to a power law, which is harder to handle near 0.
- Grid-based posterior or analytical solution? A grid is more flexible if the prior changes later; an analytical form is easier to fit.
- With a prior truncated at 0, the posterior mean may overshoot the true speed at very slow speeds. Is that a real prediction or an artefact of the model?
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
- What exactly should the figure plot: the estimate for a single measurement equal to the true speed (m = v), or the mean estimate over the measurement distribution p(m | v)? Do the two coincide, especially near 0?
- Is sensory noise that is constant in linear speed consistent with what is known about speed discrimination (Weber's law)? What did Stocker & Simoncelli (2006) assume?
- Still open from 21 September: prior shape (Gaussian vs power law), grid vs analytical posterior, overshoot at very slow speeds (probably linked to the first question), which tests would actually convince me.
