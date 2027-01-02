# Phase 3: Group A, Platform and calibration

### A-01: Dipolar condensate in a box

**Claim (verbatim).** "Here, we realize an ultracold dipolar superfluid confined in a homogeneous trapping potential" (Abstract, p. 1; Fig. 1c)

**Internal evidence.** A BEC of 50×10³ ¹⁶⁶Er atoms in a disc-shaped trap (p. 3); the mean image at ε_dd = 0.6 has a 7% density spread inside the outer 3 µm (p. 7). No thermal atoms are detected. "Homogeneous" means in the plane; the axial direction is harmonic, as the paper says.

**Literature.** Box traps are reviewed in [47]; not needed for the verdict.

**Alternatives.** A thermal or partly condensed cloud would not give the GP-like profiles. Superfluidity itself is not probed (no flow or coherence measurement); it is taken from condensation.

**Standard practice.** A flatness measurement is given (P-6, P-15). A time-of-flight condensate fraction would be optional.

**Strongest reading.** A dipolar condensate held in a trap that is flat to a few per cent away from its edge.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3; p. 7; Fig. 1c
- **Summary:** Condensate and in-plane flatness are shown; superfluidity is inferred from condensation.

### A-02: Sharpness of the walls

**Claim (verbatim).** "Sharp confining walls are formed by repulsive laser light at 370 nm." (p. 3)

**Internal evidence.** The 90 nm width is a computed, in-focus value (p. 7). The simulation section says the 370 nm focal plane is offset 2.8 µm from the 401 nm focal plane and that this is included through w(z) (pp. 10–11). The text does not say which plane holds the atoms or what w is there. If the atoms sit at the imaging focus, a 0.6 NA beam 2.8 µm out of focus would have an edge of order 1 µm or more (geometric estimate: 2.8 µm × tan 37° ≈ 2 µm for a filled pupil), comparable to the 1.4 µm peak position. No measured edge profile of the light is shown.

**Literature.** Juhász et al. find that edge accumulation depends on wall steepness [C-001].

**Alternatives.** A soft wall would broaden the initial rise, which is what Fig. 2 shows together with imaging blur.

**Standard practice.** A measured wall profile at the atoms (P-18).

**Strongest reading.** Optical walls designed to be sharp; their width at the atoms is not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; pp. 10-11; C-001
- **Would settle it:** State the atoms' position relative to the 370 nm focus and the measured or computed wall width there.
- **Summary:** The quoted width is computed in focus; the width at the atoms is not measured or stated.

### A-03: Flatness of the trap

**Check.** The bound follows from the mean image of 100 shots and includes residual noise, so it is conservative for the region analysed. It says nothing about the outer 3 µm, which was excluded and is where the edge profiles are read; the paper says so.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 7
- **Summary:** A conservative bound for the interior.

### A-04: Atom-number calibration

**Claim (verbatim).** "We find a ratio of imaged to calculated atom number of 0.73 for our low-intensity imaging, which is used to obtain all atom numbers given in the paper." (Methods, p. 8)

**Internal evidence.** Eq. (3) has the expected structure (contact shift, dipolar shift, cubed). No uncertainty is given on 0.73, on the critical number or on N. The density images are high-intensity, and how the low-intensity factor transfers to them is not described.

**Literature.** The shift formula rests on [55]–[57]; records match, contents not opened.

**Alternatives.** An error in N changes μ, η_dd and every "parameter-free" GP curve.

**Standard practice.** An uncertainty on N and its propagation to η_dd and μ (P-3, P-4).

**Strongest reading.** N is calibrated by a standard method, with unstated uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8
- **Would settle it:** The uncertainty of N and the low-to-high intensity cross-calibration.
- **Summary:** No uncertainty, and the transfer to the high-intensity images is not described.

### A-05: Atomic motion during imaging

**Check.** Recomputed from the stated Γ, τ, λ and m: 110 nm transverse and 1.1 µm axial, as printed. The optical resolution itself is never stated; the diffraction limit at NA 0.6 and 401 nm is about 0.4 µm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 8
- **Summary:** The numbers recompute.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
