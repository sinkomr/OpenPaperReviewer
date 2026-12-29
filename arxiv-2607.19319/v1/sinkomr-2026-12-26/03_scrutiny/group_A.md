# Group A scrutiny

### A-01: 13 meV threshold

**Claim (verbatim).** "we extend this sensitivity down to a 13 meV threshold" (Sec. 1, p.3–4; title; abstract)

**Internal evidence.** The paper states that, lacking absorber measurements below 13 meV, it 'conservatively' assumes sensitivity only above (p.6). So 13 meV is the edge of the FTS range, at which salting gives 65% analysis efficiency. It is not a measured detection threshold: the lowest photon calibration is 55 µm (22.5 meV). Eq. 7 with the quoted medians gives σtot = 6.0 meV at 13 meV (46% of the energy), extrapolated. The hit threshold, 4 × 2.8 meV = 11 meV, is consistent with the onset in Fig. 2.

**Literature.** [C-001] calibrates this array design with 25 µm photons, not at 13 meV.

**Alternatives.** Near-threshold hits could include noise or environment-related events; the paper reports an average pulse shape but does not show it (A-10).

**Standard practice.** A threshold is normally anchored by a measured response near it or an injected-signal validation with a stated per-channel energy scale (P-8). The per-channel energy scale of the science data is not described.

**Strongest reading.** Salted pulses of nominal 13 meV equivalent are recovered about 65% of the time; the analysis window begins at 13 meV on an energy scale calibrated with photons at 22.5 and 50 meV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.6, p.15; Fig. 2
- **Would settle it:** A monoenergetic calibration at or below 15 meV, or per-channel δx-to-meV factors with their uncertainty, in the science housing.
- **Summary:** 13 meV is the lower edge of the assumed absorber band, with extrapolated energy scale and resolution

### A-02: 65% analysis efficiency at 13 meV

**Check.** The v2 notice (https://arxiv.org/abs/2607.19319v2) reports a numerical problem in efficiency estimation without naming which efficiency, so this value cannot be relied on. In v1 it agrees with Fig. 2 (about 0.65 read from a 300 dpi crop).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: v2 notice; Fig. 2 top
- **Would settle it:** The corrected salting efficiency curve, per channel.
- **Summary:** the recoil limits and the threshold claim need this value; an efficiency estimate that the authors' notice may cover

### A-03: lowest threshold in direct detection

**Claim (verbatim).** "this conservative assumption already yields the lowest energy threshold in a DM direct detection experiment to date." (p.6)

**Internal evidence.** The paper compares with QROCODILE's 0.11 eV.

**Literature.** QROCODILE states a 0.11 eV threshold [C-006]. A web search in this run found no measured counting detector with a lower dark-matter threshold; that search is not exhaustive. Resonant and heterodyne haloscopes (for example [C-002], µeV masses) detect far lower energies and are not threshold detectors.

**Alternatives.** Not applicable.

**Standard practice.** A record claim needs the class of experiment stated (P-5).

**Strongest reading.** Among dark-matter searches that count individual energy deposits, this analysis reaches lower energies than the compared ones, even if one takes the 22.5 meV calibration point as the floor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; paper: p.6
- **Would settle it:** State the class of experiment and the calibrated floor.
- **Summary:** below the compared counting detectors, but 13 meV is an analysis edge and wave-like searches are not counted

### A-04: single-phonon sensitivity suggested

**Check.** 41 meV matches the Al phonon bandwidth in Fig. S1, and a threshold below it permits single-phonon sensitivity. The wording is 'suggestive'; no single phonon is demonstrated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.6; Fig. S1
- **Summary:** a hedged suggestion that follows from the stated threshold

### A-05: readout noise 2.8 meV

**Check.** Stated from salting with an uncertainty; 4σ = 11 meV is consistent with the efficiency onset in Fig. 2. The noise spectra are not shown, and the value inherits the δx-to-energy scale.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.6, p.15
- **Summary:** consistent with the hit threshold and the fitted resolution

### A-06: intrinsic resolutions

**Check.** The values are stated with uncertainties and match the Fig. 2 points after adding readout noise, but no calibration spectrum is shown (Fig. 7 shows pulse shape only). The 55 µm run used another housing and had a data–simulation shape mismatch attributed to an unidentified background (p.15).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.6, p.15
- **Would settle it:** The 25 and 55 µm spectra with the simulated fits, per channel.
- **Summary:** calibration spectra and their fits are not shown

### A-07: two-point resolution model

**Claim (verbatim).** "The energy dependence of the total resolution is modeled empirically as a square root sum of an unknown constant and a term linear to energy with an unknown coefficient." (p.6; Eq. 7)

**Internal evidence.** Two free parameters (σU, σF) are fit to two points with flat priors, so the functional form is untested. The model is applied from 13 to 70 meV; only 22.5–50 meV is bracketed. The band comes from the priors and the two error bars and cannot include model-form error.

**Literature.** [C-001] reports a resolving power of 1.89 at 25 µm, far from the Fano limit, so a non-Fano term is expected; it does not give the energy dependence.

**Alternatives.** An energy-proportional broadening (position or channel dependence) fits two points equally well.

**Standard practice.** A resolution model used for limits normally has at least one point beyond the number of parameters and covers the region of interest (P-8).

**Strongest reading.** An interpolation between 22.5 and 50 meV. The limits near threshold, and recoil limits at the lowest masses, depend on its extrapolation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 7; Fig. 2 middle; p.15
- **Would settle it:** A third calibration line below 20 meV; or limits recomputed with alternative forms (for example σ proportional to E plus constant).
- **Summary:** supported between the two calibration energies only

### A-08: not Fano-limited

**Check.** σ = 8.5 meV at 50 meV against a Fano floor of 2.67 meV (49.64/(2.355 × 8) = 2.6 meV from [C-001]). This holds however σU and σF are shared.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.17; C-001
- **Summary:** fitted width is well above the Fano floor, as in earlier work

### A-09: no readout drift

**Check.** Stated with a maximum fractional change of 3.4e-7. That is of order 11 meV in the paper's Fig. 7 conversion, but it is a slow baseline change between 2.5 h recalibrations and pulses are ms-scale.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.5
- **Summary:** a stated instrumental check with a number

### A-10: pulse shape down to 7

**Check.** The sentence ends 'down to 7' with no unit, no figure is given, and Fig. 1e is a single ≈20 meV pulse. This is the main evidence that near-threshold hits are not noise.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.14
- **Would settle it:** Average pulse shapes in energy bins from 13 to 40 meV against the template, with noise-only triggers for comparison.
- **Summary:** the average pulses are not shown

## Group A summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02, A-07, A-10
- Registry changes made in this phase: none
