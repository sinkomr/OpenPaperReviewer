# Group B: GW-BSE and field-response calculations

### B-01: Bright manifold near 2.34 eV

**Claim (verbatim).** "Both systems exhibit a bright excitonic manifold near 2.34 eV" (GW-BSE section, p. 6)

**Internal evidence.** Fig. 2a shows peaks near 2.34 to 2.35 eV. The extracted text reads '2. 3 4'. No convergence tests are reported for the k-mesh, band number or dielectric cutoff.

**Literature.** Not checked against other calculations.

**Alternatives.** Broadening of 72 meV FWHM merges many states into one maximum.

**Standard practice.** P-13.

**Strongest reading.** As a statement about this calculation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, S4.1-S4.2
- **Summary:** The calculated spectra show it; it lies about 0.1 eV above the measured line and above the calculated K-K gap of 2.154 eV.

### B-02: Window dipole sum up 1.46 times

**Check.** 7649.51 / 5232.59 = 1.46; note that this is about the ratio of layer numbers, 1.5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 7649.51 / 5232.59 = 1.46; note that this is about the ratio of layer numbers, 1.5.

### B-03: 4.60-fold rise compared with observed PL

**Claim (verbatim).** "Their summed strength increases by a factor of 4.60, comparable in scale to the observed 4-5-fold PL enhancement." (GW-BSE section, p. 7)

**Internal evidence.** 2408.98 / 523.77 = 4.60 checks. Fig. 1a (zero field) gives 6L/4L about 3.7 from peak heights (7.1/1.9) and about 4 above a local baseline, which is comparable to 4.6. The paper does not say which spectra give 4 to 5; with the 3L bump as background the ratio exceeds 10, and at −0.3 V/nm it is about 20 (9.5 against 0.5 in Fig. 1c).

**Literature.** None.

**Alternatives.** Agreement can arise from the choice of subset (Winter > Wintra), window and field; the total window strength rises only 1.46.

**Standard practice.** P-10, P-13: the measured PL is a population-weighted emission, which the paper itself separates from absorption strength.

**Strongest reading.** The computed interlayer-dominated strength rises 4.6 times, of the same order as the zero-field 6L/4L PL ratio of about 4; the two are different quantities, so this is not a quantitative test.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, Fig. 1c, Table S1
- **Would settle it:** Define the measured ratio (field, baseline, integration) and its uncertainty; compute a population-weighted emission for the same states.
- **Summary:** The numbers are comparable for the zero-field spectra, but the measured ratio is undefined and depends on field and baseline, and absorption strength is compared with emission.

### B-04: Redistribution explains the 6L brightening

**Claim (verbatim).** "This redistribution of optical weight into interlayer-dominated states provides a microscopic basis for the enhanced h-IX emission in 6L." (GW-BSE section, p. 7)

**Internal evidence.** Interlayer-dominated share 10.01 to 31.49 per cent (Table S1); the strength-weighted interlayer probability, which needs no threshold, rises from 29.76 to 44.62 per cent (S4.4). The fraction of states classed interlayer-dominated changes little (445 of 544, 1097 of 1273), so the rise is not a counting effect. Total window strength rises 1.46 times for 1.5 times the layers. The representative states (32.7 and 401.8 units) are single members of nearly degenerate groups (6L states 2181 to 2188 lie within 0.3 meV), so their individual strengths depend on how the group mixes.

**Literature.** Not checked against other calculations.

**Alternatives.** Only 4L and 6L are computed, so the calculation cannot show where the change sets in; population and quenching, which the paper says also set the PL (p. 8), are not modelled.

**Standard practice.** P-13: convergence and a per-layer or degeneracy-summed comparison.

**Strongest reading.** The calculation shows that in 6L a larger part of the window's dipole strength sits in states with more than half interlayer weight, gained mostly through intralayer amplitudes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S1, Table S3, Fig. 2c
- **Would settle it:** The same analysis for 3L and 5L, per layer and with degenerate groups summed, under several thresholds and windows.
- **Summary:** The share of interlayer-dominated strength rises in 6L, but total strength per layer does not, the states are not tied to the measured line, and 5L is not computed.

### B-05: Strength comes from intralayer amplitudes

**Claim (verbatim).** "The mixed excitons therefore acquire optical strength predominantly through their intralayer transition amplitudes, with a constructive contribution from intralayer–interlayer interference." (GW-BSE section, p. 8)

**Internal evidence.** 4745.21+12.24+439.53+35.61 = 5232.59; 6923.10+20.24+673.37+32.80 = 7649.51; intralayer share of the increase 90.1 per cent.

**Literature.** Consistent with the usual borrowing picture [C-005].

**Alternatives.** The split depends on the layer partition, which is stated.

**Standard practice.** P-13.

**Strongest reading.** As written, within the calculation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S3
- **Summary:** Table S3 sums correctly and shows intralayer and cross terms carrying nearly all the increase.

### B-06: Field model captures the measured lengths

**Claim (verbatim).** "The model captures the experimental Å-scale separation and the smaller 6L value over this interval" (GW-BSE section, p. 8; S4.6)

**Internal evidence.** S4.6 sorts eigenvalues at each field and fits the n-th one; 'its excitonic composition can change'. The basis holds 2029 states over about 0.45 eV (4L, mean spacing 0.22 meV) and 4534 (6L, 0.1 meV), while the fitted shift over the interval is 25 to 30 meV, over a hundred mean spacings. A level at fixed rank then tracks how the density of states moves, not the Stark shift of one bright exciton. Neighbouring ranks give nearly identical slopes (2.72 to 2.76 Å for eight 6L levels), as that reading predicts. The 4L curves are stepped, with residuals up to 4.4 meV.

**Literature.** None.

**Alternatives.** An average drift of interlayer-rich states could give Å-scale slopes without describing the h-IX. The fit interval (−0.35 to −0.14 V/nm device field) is chosen, and the measured lengths used for comparison shift by about 11 per cent with the cited dielectric constants (A-05).

**Standard practice.** P-13, P-6.

**Strongest reading.** The frozen-basis model yields Å-scale average slopes of fixed-rank levels; it is not shown to give the h-IX dipole.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: S4.6, Fig. S5, Table S4
- **Would settle it:** Field-dependent spectra weighted by dipole strength, following the bright peak (or eigenvector overlap), for 4L, 5L and 6L.
- **Summary:** The model follows the n-th eigenvalue of a very dense spectrum, which need not be the same exciton at different fields.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
