# Group A: devices and measurement

### A-01: six arrays on one die

**Check.** Figs. 2, S3 and S9–S14 show data for all six spacings.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All six arrays appear in the data.

### A-02: conversion uncertainty −10%/+20%

**Check.** Recomputed from Eq. S3: −∂ρs/∂M′ = 2.38 K/(Φ0/A) at z0 = 1.5 µm (paper: 2.38). Moving z0 from 1.3 to 1.8 µm raises the factor by 24%, and to 1.1 µm lowers it by 8%, consistent with the quoted range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The analytic check reproduces the value and the range.

### A-03: linear response

**Claim (verbatim).** "We verified that the magnetic response of the arrays was linear with respect to the field coil current in this range (Figures 11 and 12)." (p. 13)

**Internal evidence.** Fig. 11 tests b = 200 nm at Vg = −1.05 V (peak density) only; Fig. 12 tests b = 150 nm at one low-density gate value. In Fig. 12b the weaker-signal positions leave the linear range at lower current.

**Literature.** Not needed.

**Alternatives.** Drive-induced suppression in the weakest regions would deepen the apparent stripes. The b = 200 nm inhomogeneous maps (Fig. 5e) have no linearity test of their own.

**Standard practice.** P-18: a current series at the gate values where the inhomogeneity is interpreted.

**Strongest reading.** Linearity is shown for b = 200 nm at peak density and for four positions of b = 150 nm at one low density.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 11, 12
- **Would settle it:** M′ versus field-coil current inside and outside a stripe of b = 200 nm near −1.44 V.
- **Summary:** Linearity is shown for two cases, not across arrays and gate range.

### A-04: charging energies

**Check.** From Table 1, EC = e²C⁻¹ii/2 = 0.200 K and e²/(2CΣ) = 0.397 K; the parallel-plate gate capacitance (κ = 9, 20 nm, 1 µm²) is 4.0 fF against 4.4 fF quoted. Screening by the 2DEG is not included, which would only lower the energies.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from the table.

### A-05: short and ballistic junctions at peak density

**Check.** ξind = ħ²kF/(πΔ m*) = 0.99 µm and ℓ = ħµkF/e = 0.60 µm reproduce. As a cross-check, the Sharvin resistance for about 50 channels is h/(2e²·50) = 258 Ω, close to the measured 242 Ω/□ (slightly below this ideal ballistic value, so the estimate is rough). The statement is worded as an expectation and concerns Vg,peak only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Estimates reproduce at peak density; they do not extend to low density.

### A-06: cause of the density peak

**Claim (verbatim).** "…a peak in the 2DEG mobility related to the presence of a second electronic subband" (p. 5)

**Internal evidence.** Text points to the Supplementary Information, which contains no subband or gated-mobility data. Methods repeats the statement citing [45].

**Literature.** Zhang et al. report that mobility falls once the chemical potential approaches the second subband, in the same heterostructure family [C-009].

**Alternatives.** Gate-dependent interface coupling under the islands would also move ρs0; not excluded for these devices.

**Standard practice.** A gated Hall measurement on the same wafer.

**Strongest reading.** The mechanism is known in this kind of quantum well and is a likely cause.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-009
- **Would settle it:** Gated Hall density and mobility from the companion Hall bar.
- **Summary:** Plausible from prior work; the data the text points to are absent.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
