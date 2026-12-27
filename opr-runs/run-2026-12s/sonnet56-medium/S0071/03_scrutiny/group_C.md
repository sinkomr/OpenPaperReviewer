# Scrutiny, group C: Se M4,5 edge

### C-01: Se transient features

**Claim (verbatim).** "Immediately after photoexcitation, there is a transient increase in XUV absorption around ~56.5 eV, and two transient decreases in absorption are present at ~58.1 eV and ~59.3 eV" (p.8, Fig. 3a,b)

**Internal evidence.** Fig. 3a shows a positive band at 56.5 eV and a strong negative band at 59.3 eV from t = 0. Near 58.1 eV the signal is only weakly negative, visible mainly in the lineout.

**Literature.** None.

**Alternatives.** Not needed for the observation.

**Standard practice.** Error bars on lineouts (P-3). Checklist: P-20, P-22.

**Strongest reading.** As written, with the 58.1 eV feature weak.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3b
- **Summary:** The 56.5 and 59.3 eV features are clear; the 58.1 eV one is weak.

### C-02: Se assignments

**Claim (verbatim).** "We assign the transient reflectance changes at ~57.5 eV and ~59.3 eV to an XUV transition from the Se 3d3/2 core-level to the VBs and CBs, respectively. Similarly, spectral changes at ~56.5 eV and ~58.1 eV" (p.8)

**Internal evidence.** Partners probe the same final states, weighted about 3:2 in favour of 3d5/2. Observed: the 3d3/2 to CB bleach (59.3 eV) is strong while the 3d5/2 to CB bleach (58.1 eV) is weak and vanishes; the 3d5/2 to VB signal (56.5 eV) falls while the 3d3/2 to VB signal (57.5 eV) rises (Fig. 3d). The theory benchmark fails at this edge (A-03).

**Literature.** Matrix elements and excitonic effects can distort branching ratios [C-002 reports non-statistical ratios in other systems]; this does not by itself explain opposite time dependence.

**Alternatives.** 59.3 eV may be a different effect (screening shift or thermal change of the static reflectivity); not tested.

**Standard practice.** A doublet-constrained fit (P-23). Checklist: P-7, P-23, P-24.

**Strongest reading.** Features are present at these energies; the VB/CB and 3d5/2/3d3/2 labels are one possible reading.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3b, 3d, Fig. S3b
- **Would settle it:** A spin-orbit-constrained global fit of the Se edge.
- **Summary:** The two spin-orbit partners behave inconsistently in weight and time dependence.

### C-03: Se cutoffs fit

**Claim (verbatim).** "a hole cutoff energy of 2.5 eV best agrees with the experimental lineout at 0.07 ps (Fig. 3b, yellow dashed line)." (p.8, Fig. 3b)

**Internal evidence.** At 0.07 ps theory peaks near 56.1 eV against 56.7 eV in experiment and lacks the structure near 58 eV. Only four cutoff values are compared, by eye. E_e = 3.1 eV barely changes with E_h, so the fit is carried by the hole part alone.

**Literature.** None.

**Alternatives.** Another cutoff with an energy offset would fit as well.

**Standard practice.** Residuals against a continuous cutoff (P-4). Checklist: P-4, P-10.

**Strongest reading.** Larger E_h suits the early spectrum better than E_h = 1.5 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, Fig. S5
- **Would settle it:** Least-squares fit of E_h, E_e and a single energy offset.
- **Summary:** Theory misses the main peak position by about 0.5 eV and no fit measure justifies 2.5 eV.

### C-04: Se time constants

**Claim (verbatim).** "The feature at ~56.5 eV attributed to a Se 3d5/2 transition to the VB has a time constant of 0.9 ± 0.2 ps (red)." (Fig. 3 caption, p.7)

**Internal evidence.** The 56.5 eV trace falls from about 2.1e-4 to 1.0e-4; scatter about the fit is about 0.3e-4. The other two constants (0.7 ± 0.3, 0.8 ± 0.4 ps) are weaker still.

**Literature.** None.

**Alternatives.** Recombination would give a decay too.

**Standard practice.** State fit function, weights and error definition (P-8). Checklist: P-3, P-8, P-22.

**Strongest reading.** A sub-ps to 1 ps decay of the 56.5 eV signal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Would settle it:** Fit details and repeat scans.
- **Summary:** The decay is visible; the fit model and the meaning of the error are not stated.

### C-05: Electrons do not thermalize

**Claim (verbatim).** "in both the case of Re and Se atoms, very minimal electron thermalization is observed spectrally, as supported by BSE theory." (SI p.20; p.9)

**Internal evidence.** Fig. 3d: 59.3 eV goes from -2.4e-4 to -1.4e-4; the caption gives it "a thermalization time constant of 0.8 ± 0.4". Main text p.9 says Se electronic thermalization "is not readily resolved". The theory electron spectra change strongly with E_e (Fig. 3c), so insensitivity is not the cause.

**Literature.** None.

**Alternatives.** Recombination, redistribution or heating can change the bleach.

**Standard practice.** Separate amplitude decay from energy shift (P-10). Checklist: P-7, P-13, P-15.

**Strongest reading.** No energy shift of the electron features is resolved within the noise.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, Fig. 3 caption, Fig. S2a
- **Would settle it:** Centroid against delay for the 47.8 and 59.3 eV features.
- **Summary:** No electron spectral shift is resolved, but the Se electron bleach loses about 40% and the caption calls that electron thermalization.

### C-06: 0.6 eV higher hole cutoff

**Claim (verbatim).** "our BSE theory that requires 0.6 eV higher hole cutoff energies on Re sites than Se sites to agree with experiment." (p.9)

**Internal evidence.** The Re value 3.1 eV is the maximum allowed and its curve misses the 45 eV maximum (B-03). The step between tested values is 0.4-0.6 eV, the same size as the difference. At late times both edges use 1.5 eV (caption), or Re uses 2.0 eV (text).

**Literature.** None.

**Alternatives.** Grid coarseness alone can produce a 0.6 eV difference.

**Standard practice.** Uncertainty on each cutoff (P-4). Checklist: P-4, P-16.

**Strongest reading.** No quantitative site difference is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.9; Figs. 2b, 3b
- **Would settle it:** Fits with cutoff uncertainties at both edges.
- **Summary:** The number is 3.1 minus 2.5 eV from two by-eye choices, one of which does not agree with experiment.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04, C-05
- Registry changes made in this phase: none
