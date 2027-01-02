# Phase 3: Group F, Tri-signal experiment

### F-01: Tri-signal loop

**Claim (verbatim).** "Autonomous decision-making jointly driven by three X-ray signals across two synchrotron beamlines was also demonstrated." (Abstract)

**Internal evidence.** SI S3 describes a multi-task GP with asynchronous XANES. The XANES points sit at preset durations (Fig. S8c), dispatched from CMS selections. Selection used posterior variance, so values act only through hyperparameters. No log or counterfactual is given. Fig. S8d labels a spectrum "7200 s, 805 °C" although the twins were 300–5400 s.

**Literature.** An earlier two-beamline autonomous study involving BMM is not cited [C-007]; the paper does not claim priority.

**Alternatives.** The point sequence may be essentially the same with scattering signals alone.

**Standard practice.** P-22: no comparison.

**Strongest reading.** Three signals from two beamlines were collected and modelled in a shared loop.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4, SI S3, Figs. 7, S8
- **Would settle it:** The run log with arrival times of XANES spectra and point selections, and a replay with the XANES task removed.
- **Summary:** A three-task model across two beamlines is described and its data shown; no evidence shows the XANES values changed which points were measured.

### F-02: Kinetic XANES boundary

**Claim (verbatim).** "The chemical boundary from XANES slopes toward lower temperatures with increasing heating time, indicating a time-dependent, thermally activated change in the Cr chemical state that is limited by kinetics." (Sec. 3.7, p. 35)

**Internal evidence.** Each duration is one twin; the white-line energy takes steps of about 0.5 eV over a 2.5 eV range and the height varies by about 7 %, both min-max scaled with equal weight. The boundary is a 50 % contour of a smoothed map without error.

**Literature.** None.

**Alternatives.** Film-to-film or atmosphere differences between twins, or continued oxidation, would tilt the boundary.

**Standard practice.** P-13, P-21.

**Strongest reading.** Cr K-edge changes extend to lower temperature in the longer-annealed twins.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 7b, 7c, S8c
- **Would settle it:** Fixed-position spectra for all durations with a repeat film, or in-situ XANES.
- **Summary:** The trend is what oxidation kinetics would give, but time is carried by six different films with no replicate or uncertainty.

### F-03: Flat boundaries

**Check.** Fig. 7c shows nearly flat lines apart from the first 1000 s of the GISAXS line. They are 50 % contours, without uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a, c
- **Summary:** Fig. 7c shows both, apart from the GISAXS line rising to about 800 °C near t = 0.

## Group F summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
