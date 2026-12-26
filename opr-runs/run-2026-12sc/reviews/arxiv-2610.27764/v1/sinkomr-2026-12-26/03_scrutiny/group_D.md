# Group D: Search and analysis

### D-01: ten one-day runs

**Check.** 5400 = 27 × 200; 86400 s / 5400 = 16 s per spectrum if there is no dead time. Run dates are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Internally consistent.

### D-02: processing pipeline

**Claim (verbatim).** "The resulting 27 power spectra were processed following a slightly adjusted version of the method used in previous haloscopes, such as the ADMX experiment [39]" (p. 3)

**Internal evidence.** Appendix E gives SG baseline removal and inverse-variance weighting. The adjustments, SG window and order, bin width, lineshape treatment, excluded bins and efficiency are not given. 830723 bins in 5–60 kHz differs from 55 kHz × 16 s = 880000.

**Literature.** [39] was not opened.

**Alternatives.** Signal loss. A quadratic SG filter removes a fraction of a one-bin signal: 0.49, 0.21, 0.044, 0.022 for windows 5, 11, 51, 101 bins (limit on g too strong by factors 1.39, 1.12, 1.02, 1.01). The halo linewidth, about f × 6e-7 (0.014 Hz at 24 kHz, 0.035 Hz at 60 kHz), is below a 0.0625 Hz bin but can straddle two bins.

**Standard practice.** Inject synthetic signals and report recovery (P-9, P-20).

**Strongest reading.** A conventional power-excess pipeline whose efficiency is unknown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. E, p. 4
- **Would settle it:** SG parameters and a signal-injection test.
- **Summary:** Key parameters and the signal efficiency are missing.

### D-03: 1728 hypotheses in Run 1

**Check.** A count, shown in Fig. 16a. Unit Gaussian noise would give 830723 × 0.00135 = 1121 ± 33; 1728 is 1.54 times that, so σ_a underestimates the scatter or there are real non-noise features. The paper does not remark on it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The count stands; it exceeds the Gaussian expectation.

### D-04: reject if below 3 in any run

**Claim (verbatim).** "once the standardized PE at a certain frequency bin was below 3 in any run, this axion hypotheses should be rejected [41]." (p. 4)

**Internal evidence.** Assume equal runs, Gaussian noise, steady signal. The combined uncertainty is σ_run/√10; a 95 % limit with zero excess is 1.96 σ_run/√10 = 0.62 σ_run. A signal of that strength exceeds 3σ_run in one run with probability P(z > 2.38) = 0.009. It would be rejected almost surely. For a 95 % chance of passing all ten runs, each run needs probability 0.995, a mean of 5.6 σ_run: 9 times the limit in power, 3 times in g_aee.

**Literature.** In the framework of Palken et al., thresholds are chosen from the false-negative rate of the whole procedure [C-002]. [41] allows rejection on any scan below threshold, but not at a threshold with an uncontrolled miss rate.

**Alternatives.** Not applicable.

**Standard practice.** Set thresholds for a target miss rate, or test the combined spectrum (P-19).

**Strongest reading.** The rule removes candidates that are not strong and persistent; it excludes nothing near the quoted limit.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4, App. F; C-002
- **Would settle it:** The false-negative rate of the rule against injected g_aee, and the combined-spectrum candidate search.
- **Summary:** The veto would discard a real signal at the quoted sensitivity almost always.

### D-05: all rejected, so bounds can be set

**Claim (verbatim).** "After 10 runs, all axion hypotheses have been rejected, so upper bounds on the axion-electron coupling with a confidence level of 95% can be established using the Bayesian method" (p. 4)

**Internal evidence.** Fig. 16b shows none left at index 9. It also shows at least about 50 distinct markers at index 2 (noise alone at the observed rate: 1728 × 0.0021 = 3.6), 8 at index 7 and one at index 8 near 22 kHz. Chance does not give eight successive 3σ excesses in one bin (below 1e-20 per bin). These are persistent features, several near round frequencies (20, 22, 30, 33, 44 kHz; read by eye). They are not identified. The significance of bins in the combined 10-run data (Fig. 17) is not reported.

**Literature.** A Bayesian analysis can use all data without thresholds [C-002].

**Alternatives.** Intermittent electronic or environmental lines are the likely cause (my hypothesis); nothing in the paper tests it. A line absent in one run is rejected by the rule, which would equally reject an intermittently recorded signal.

**Standard practice.** Trace persistent candidates with a null: input disconnected, ferrite removed or axis rotated (P-6, P-7, P-18).

**Strongest reading.** No bin passed the rule. Per-bin upper limits computed from the combined data can be quoted regardless, and are weak where excesses are large (spikes in Fig. 18). The paper does not show that no signal-like excess is present.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** D-04
- **Basis:** paper: Figs. 16a, 16b, 17, 18
- **Would settle it:** A list of persistent bins with their combined significance and an identification test.
- **Summary:** Persistent excesses over up to eight runs are neither identified nor evaluated in combination.

### D-06: daily-modulation normalization

**Claim (verbatim).** "to ensure that a possible axion signal would have the same amplitude in every spectrum, the power excess spectra should be normalized to the real-time axion signal amplitude" (App. E)

**Internal evidence.** Fig. 13 shows a projection from 1 to about −0.1. Orientation, latitude, run times and the velocity model are not given.

**Literature.** Daily modulation is expected [C-010].

**Alternatives.** The halo velocity dispersion adds a random component along the axis, so the expected power never vanishes; a mean-velocity template ignores it.

**Standard practice.** State the velocity model and geometry.

**Strongest reading.** Normalization for the mean wind only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 13, Eq. E2
- **Would settle it:** The template with geometry and dispersion.
- **Summary:** Geometry is unstated and dispersion is ignored.

### D-07: Bayesian limit

**Claim (verbatim).** "To estimate the constraints on the axion-electron coupling gaee, a Bayesian analysis is employed." (App. G)

**Internal evidence.** No prior is stated. G1 is a density in (g/g_ref)² but is normalized over dg; G3 integrates dg to a limit written as g². G2 has √(2πσ) for √(2π)σ.

**Literature.** Not needed.

**Alternatives.** Prior choice: with no excess, a prior flat in g² gives a 95 % limit of 1.96σ in power, flat in g gives 1.56σ (g limit 11 % stronger).

**Standard practice.** State prior and variable (P-2).

**Strongest reading.** A Gaussian-likelihood Bayesian limit with an ambiguous prior.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. G1–G3
- **Would settle it:** The prior and corrected equations.
- **Summary:** Equations are inconsistent and the prior is unstated.

### D-08: range 1 to 60 kHz

**Claim (verbatim).** "constraints on the axion-electron coupling can be established in the frequency range from 1 kHz to 60 kHz." (App. F)

**Internal evidence.** All data, limits and the abstract cover 5–60 kHz; p. 3 says the spectrum was truncated at 5 kHz.

**Literature.** Not needed.

**Alternatives.** Left over from a draft range (my guess).

**Standard practice.** One range throughout (P-14).

**Strongest reading.** 5–60 kHz.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 3, Figs. 16–18
- **Would settle it:** Correcting the range.
- **Summary:** No constraint is shown below 5 kHz.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04
- Registry changes made in this phase: none
