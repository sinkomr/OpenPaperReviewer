# Group C: Analysis and limits

### C-01: Gaussian residuals

**Claim (verbatim).** "The residuals follow a Gaussian distribution, confirming the expected statistical behavior." (p. 4)

**Internal evidence.** Fig. 4c shows one of 90 datasets, with a fit that follows the histogram. No test statistic. Representative spectra average 1 to about 50 acquisitions, so bin noise should differ between bins by up to a factor of several, yet one σR is used per dataset.

**Literature.** None needed.

**Alternatives.** A mixture of widths can look nearly Gaussian at the resolution of Fig. 4c while under-covering the noisiest bins.

**Standard practice.** Normalise each residual by its expected noise and compare with a unit Gaussian (P-9).

**Strongest reading.** In the dataset shown, the pooled residuals look close to Gaussian.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, p. 3 range of N
- **Would settle it:** histogram of residuals divided by per-bin expected noise, all datasets.
- **Summary:** One dataset, pooled over unequal noise levels.

### C-02: no candidate

**Claim (verbatim).** "No dark-matter candidate was observed" (Abstract)

**Internal evidence.** Criterion (3) is stated; σR values are given; applied to 90 datasets. Fig. 4a shows no bin above threshold in the one shown.

**Literature.** None needed for a statement of what was observed.

**Alternatives.** A signal could be missed in the uncovered 6%, or reduced by the baseline subtraction (C-03). The claim is about what was observed with this criterion.

**Standard practice.** P-5, P-9. M was chosen to minimise the residual spread on the same data, which is disclosed.

**Strongest reading.** No bin in the analysed data exceeded the stated threshold.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Threshold criterion stated; no excess reported.

### C-03: 95% detection probability

**Claim (verbatim).** "where Plim is the minimum DM signal power that would be detected with 95% probability, given the 5σR detection threshold." (p. 4; superscript omitted)

**Internal evidence.** Eqs. (1) and (7) are algebraically correct integrals. No step measures whether a signal of power PDM raises the analysed bin power by PDM. Three effects are not treated:
1. The local mean uses neighbouring bins, whose cavities overlap the same signal. In the reviewer's linear model (Lorentzian + constant fit, Eq. (2), signal at bin centre) this removes about 30% of the signal for M = 3 and a 5 kHz linewidth, 12% for M = 3 at 20 kHz, and 1–9% for M = 12–30.
2. F assumes the dark photon sits at the bin centre. At a bin edge the same model gives a limit on ε weaker by up to about 19% (20 kHz linewidth) to 26% (35 kHz) when the response of the fit is included (24% to 34% from the change in overlap alone), and about 5% at a quarter-width.
3. The line shape is taken as a Lorentzian, not a halo velocity distribution.
The same model finds the Eq. (1) estimator itself recovers 0.9–1.0 of a narrow excess, so the fit step is not a large loss.

**Literature.** [C-003] quantifies the attenuation from its baseline filter by simulation and combines overlapping data with line-shape weights. [C-004] describes synthetic-signal injection for measuring recovery.

**Alternatives.** Not applicable.

**Standard practice.** Injection or Monte Carlo of the full pipeline (P-4, P-10, P-11).

**Strongest reading.** Plim is the threshold-based power for an ideally recovered signal at bin centre.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (2), (3), (9); C-003
- **Would settle it:** inject synthetic signals of known power at random frequencies and report the recovered fraction and the fraction above threshold.
- **Summary:** Signal recovery efficiency is assumed, never measured or simulated.

### C-04: limits on ε

**Claim (verbatim).** "we derived 95% confidence-level constraints on the kinetic mixing … reaching a mean sensitivity of εfix ∼ 8.7 × 10−13 and εrand ∼ 2.1 × 10−13, respectively." (Abstract)

**Internal evidence.** The ratio 8.7/2.1 = 4.1 matches √((1/3)/0.019) = 4.2. An independent estimate at 8.09 GHz (σR = 3 × 10^−20 W, Plim = 6.645 σR, Veff ≈ 4.5 × 10^−5 m³ read from [C-001] Fig. 3a, linewidth 20 kHz, β = 1) gives εrand ≈ 1.8 × 10^−13, so the scale is right. Fig. 5 shows values from about 1.3 to 3 × 10^−13 (random). No uncertainty is given: gain (spread ≈15%), Tsys (±14%), Veff (simulation), Q, β are not propagated. The paper does not give Veff or Q values used.

**Literature.** ρDM = 0.45 GeV/cm³ is conventional. cos²θ, see C-05.

**Alternatives.** Not applicable.

**Standard practice.** Uncertainty budget and measured recovery efficiency (P-2, P-10).

**Strongest reading.** Kinetic mixing above roughly 10^−13 (random) and 10^−12 (fixed) is disfavoured over the analysed frequencies, to perhaps a few tens of per cent in ε; the 95% label is not calibrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Eqs. (8)–(9), Fig. 5; C-001; C-003
- **Would settle it:** injection-calibrated limits with an uncertainty budget and the per-frequency Q, β and Veff.
- **Summary:** Right order of magnitude; efficiency and uncertainties missing.

### C-05: cos²θ for fixed polarization

**Claim (verbatim).** "whereas cos2 θ ∼ 0.019 in the fixed-polarization scenario [5]." (p. 4)

**Internal evidence.** None; the orientation of the cavity axis is not stated (C1 on top suggests vertical).

**Literature.** [C-002] gives ≈0.025 for short measurements with a zenith-pointing cavity at 95% confidence, and 0.019 for limits quoted at 90%.

**Alternatives.** The authors may have computed their own factor; they cite [5].

**Standard practice.** P-12.

**Strongest reading.** 0.019 is a slightly conservative choice for a 95% limit.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002, footnote 10 and Table I
- **Would settle it:** the latitude, orientation and time per frequency used to derive the factor.
- **Summary:** Source's 0.019 is for 90% confidence; 95% gives 0.025.

### C-06: exclusion above 8.7 × 10^−13 over the whole range

**Claim (verbatim).** "The new results presented in this work exclude kinetic mixing values above ε ∼ 8.7 × 10−13 at 95% confidence level over the frequency range 7.74 − 8.75 GHz" (Fig. 5 caption)

**Internal evidence.** The abstract calls 8.7 × 10^−13 a mean. In the Fig. 5 inset the fixed-polarization boundary rises to about 1.2 (± 0.1) × 10^−12 at the low-mass end; 6% of the range was not covered.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** P-7, P-8.

**Strongest reading.** Frequency-dependent limits averaging about 8.7 × 10^−13 (fixed) over the covered 94%.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5 inset, abstract, p. 3
- **Would settle it:** a table of limits and gaps by frequency.
- **Summary:** A mean is stated as a bound; parts of the range are weaker or uncovered.

### C-07: all plotted limits from Ref. [5]

**Claim (verbatim).** "All limits assume a local dark matter density of ρDM = 0.45 GeV cm−3 and are taken from Ref. [5]." (Fig. 5 caption)

**Internal evidence.** The caption lists works dated up to 2025, for example [52] and [55].

**Literature.** [C-002] was published in 2021 and points to an online repository for its data.

**Alternatives.** The limits were probably taken from that repository in a later version; this is not stated.

**Standard practice.** P-8.

**Strongest reading.** The limits come from a compilation linked to [5].

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: reference list years; C-002
- **Would settle it:** cite the repository and its version.
- **Summary:** A 2021 paper cannot contain 2025 limits.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04
- Registry changes made in this phase: none
