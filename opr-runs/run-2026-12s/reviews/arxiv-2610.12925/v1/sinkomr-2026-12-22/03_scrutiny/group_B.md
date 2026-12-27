# Phase 3: Group B, Lattice dynamics and Raman

### B-01: Four Raman modes

**Claim (verbatim).** "Polarized Raman spectroscopy identifies all four Raman-active phonon modes (A1g + E1g + 2E2g), consistent with the hexagonal crystal symmetry." (Abstract; Sec. 3, Fig. 2)

**Assessment.** Four peaks appear at 117, 224, 243 and 280 cm-1, within 6 cm-1 of the DFPT values, and factor-group counting for Ti 4f, As 2a and As 2c gives exactly A1g + E1g + 2E2g (recomputed). The polarization dependence supports the assignment apart from the shortfalls in B-05.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Four peaks at 117, 224, 243, 280 cm-1 match the calculated modes and symmetry count.

### B-02: Dynamical stability

**Check.** Fig. 2a shows no negative frequencies along the path. 'Confirming' is read as harmonic stability of the calculated structure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** No imaginary branches are plotted.

### B-03: Eigenvector weights

**Claim (verbatim).** "in-plane E1g (221 cm−1) and E2g(2) (237 cm−1) modes are predominantly Ti-derived (100% and 87%, respectively)" (Sec. 3, Fig. 2b)

**Assessment.** E1g involves only the 4f Ti site, so 100 % is required by symmetry. The two E2g modes span one Ti (4f) and one As (2c) coordinate. Their mass-weighted eigenvectors are orthogonal, so their Ti weights add to 100 %. With 48 % for E2g(1) the other must be 52 %, not 87 %. Reading the 48/52 split as per-atom amplitude, summed amplitude or summed squared amplitude (four Ti, two moving As) and applying the same definition to E2g(2) gives about 46 %, 77 % or 73 %, not 87 %. The convention is not stated, hence Medium confidence.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, E2g(1) 48% Ti
- **Would settle it:** Print the mass-normalized eigenvectors and define the percentages.
- **Summary:** 87 % Ti for E2g(2) is incompatible with 48 % Ti for the orthogonal E2g(1).

### B-04: Mean deviation

**Claim (verbatim).** "The mean absolute deviation is only 4.2 cm−1, with DFPT systematically underestimating the measured frequencies by 1–3%." (Sec. 3)

**Assessment.** |117-116|, |224-221|, |243-237|, |280-274| = 1, 3, 6, 6 cm-1; mean 4.0 cm-1, not 4.2. The relative range is 0.9-2.5 %. Fig. 2's eigenvector panel labels A1g 276 cm-1, which would give 3.5 cm-1.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. 3
- **Would settle it:** Correct the value and use one A1g frequency throughout.
- **Summary:** The quoted frequencies give 4.0 cm-1.

### B-05: Polarization selection rules

**Claim (verbatim).** "Agreement between experimental polar responses and the analytical symmetry predictions corroborates the designated mode assignments" (Sec. 3, Fig. 2e-j)

**Assessment.** The E2g and A1g parallel-channel lobes are twofold and mutually oriented as expected, and E1g in the crossed channel is fourfold. But Eq. (1) requires E1g in the parallel channel to be four equal lobes with zeros; Fig. 2h shows unequal lobes on a large floor. The solid lines pass through every point and look like connecting lines rather than fits to the tensor forms; no fit parameters are given (P-13).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h, 2d, Eq. (1)
- **Would settle it:** Plot the tensor-form fits with a single crystal-axis angle and fitted background.
- **Summary:** A1g and E2g follow the expected pattern broadly; the E1g parallel-channel data do not follow sin2 of twice the angle.

### B-06: Resonant Raman intensities

**Claim (verbatim).** "First-principles resonant Raman intensity calculations [36] yield an intensity distribution that closely mirrors the experimental profile" (Sec. 3, Fig. 2c)

**Assessment.** In the plotted spectra the calculated A1g line is very weak, while the measured 280 cm-1 peak is among the strongest; calculated E1g and E2g(2) ratios also differ. The 0.21 eV difference between the calculated (2.54 eV) and measured (2.33 eV) laser energies is put down to DFT band-gap underestimation, but TiAs is a metal in the paper's own bands (Fig. 4a) and no gap or transition is identified.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2 spectrum panel
- **Would settle it:** Show calculated intensities against laser energy and identify the resonant transition.
- **Summary:** Calculated A1g is the weakest line while measured 280 cm-1 is strong; the offset explanation invokes a band gap a metal does not have.

### B-07: Extra Raman features

**Claim (verbatim).** "weak spectral features observed at 153, 175, and 206 cm−1 are assigned to disorder-activated scattering from non-zone-center states induced by slight off-stoichiometry" (Sec. 3)

**Assessment.** The features are not labelled in Fig. 2 and are hard to separate from noise in the plotted spectrum. Neither a disorder series nor the calculated phonon DOS comparison is given. The second-order assignment above 303 cm-1 is likewise asserted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** Magnified spectra with fits, and dependence on composition or excitation energy.
- **Summary:** The features are not marked or evident and no test of the assignment is made.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
