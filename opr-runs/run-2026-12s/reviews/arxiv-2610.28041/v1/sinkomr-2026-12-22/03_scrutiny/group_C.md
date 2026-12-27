# Phase 3: Group C, Crystal-field spectroscopy

### C-01: Observed excitations

**Check.** Fig. 3a and 3d show the bands at these energies; 9.9 meV is weak.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, d
- **Summary:** Visible as flat bands and peaks.

### C-02: Nothing below 4 meV

**Claim (verbatim).** "Measurements with lower Ei of 19, 12.5, and 7.5 meV reveal neither additional CEF excitations below 4 meV nor resolvable splitting of the observed modes." (Sec. III.C, p. 5)

**Internal evidence.** No figure or supplement shows these spectra.

**Literature.** Not needed.

**Alternatives.** Weak modes near the elastic line could be hidden.

**Standard practice.** Show the spectra with their resolution (P-9).

**Strongest reading.** The 30 meV data show no mode between the elastic line and 4 meV (Fig. 3a).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** The low-Ei spectra.
- **Summary:** The lower-energy spectra are not shown.

### C-03: Doublet isolated by about 4 meV

**Claim (verbatim).** "arising from a well-isolated Kramers ground-state doublet separated from the first excited crystal-electric-field level by approximately 4 meV." (Abstract)

**Internal evidence.** 4 meV is 46 K, hundreds of times TN. The Table II parameters give first excited levels of 4.23 and 3.61 meV for the two sites (diagonalization by this review). Er3+ (odd electron number) doublets are Kramers doublets.

**Literature.** Not needed.

**Alternatives.** A phonon is excluded by the Q and T dependence (Fig. 3c, d).

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, d
- **Summary:** A strong 4 meV mode at base temperature; far above TN.

### C-04: Pronounced easy-axis anisotropy

**Claim (verbatim).** "Magnetization measurements and inelastic neutron scattering establish an effective spin-1/2 description of its low-temperature magnetism with pronounced easy-axis anisotropy" (Abstract)

**Internal evidence.** High-field intercepts give c/ab = 1.54. Diagonalizing Table II (this review), the ground-doublet g values are (ab, c) = (5.63, 8.24) and (4.81, 5.79) for the two sites, ratios 1.46 and 1.20. The paper reports neither. At 1.8 K the low-field susceptibility is larger in-plane (B-01). Inelastic scattering on powder does not by itself fix the anisotropy axis.

**Literature.** The earlier study calls the compound "nearly isotropic" [C-001].

**Alternatives.** The authors can point to the 1.8-5 K Curie-Weiss moments (9.25 and 6.55 muB, ratio 1.41) and attribute the crossing at 1.9 K to the different theta, which contains interactions. That keeps c as the single-ion easy axis, but at a ratio that is moderate. The high-field c/ab difference can partly reflect the large in-plane Van Vleck slope (B-02).

**Standard practice.** Quote the doublet g tensor with uncertainty, ideally from an independent probe (P-4, P-12).

**Strongest reading.** A well-isolated effective spin-1/2 doublet with moderate c-axis single-ion anisotropy (g ratio about 1.4 to 1.5 from bulk data; 1.2 and 1.46 per site in a non-unique solution that misses some data, C-05); low-temperature bulk response close to isotropic near 2 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 2b, 3f, 3g; Table II; C-001
- **Would settle it:** g tensors from EPR, or from polarized or single-crystal neutron spectroscopy, and chi(T) below 1.8 K.
- **Summary:** The effective doublet stands; the easy-axis character is moderate and is not seen in the 1.8 K low-field response.

### C-05: CEF fit

**Claim (verbatim).** "The best-fit results are shown in Fig. 3(d–g), and the corresponding set of CEF parameters is listed in Table II." (Sec. III.C, p. 5)

**Internal evidence.** This review rebuilt both Hamiltonians from Table II; the magnetization matches the plotted fit curves (7 T, 1.8 K: c 5.20, ab 4.62 muB). Against the data: c at 7 T 5.2 versus 4.6; ab at 7 T 4.6 versus 4.35; ab at 2 K and 500 Oe 0.14 versus 0.22 muB. Levels are 4.2, 6.0, 10.3, 15.7, 17.6, 25.4, 27.8 (site 1) and 3.6, 12.4, 15.3, 52, 69, 94, 107 meV (site 2): none at 63 meV (nearest 52 and 69), and Fig. 3e shows the fitted peak near 50 meV where the data peak near 60.

**Literature.** PyCrystalField is cited [49] (not opened).

**Alternatives.** Other parameter sets may fit; the paper says the set is representative and underconstrained.

**Standard practice.** Report fit quality, g tensors and the alternative solutions (P-20, P-24).

**Strongest reading.** A non-unique set that reproduces the 4-18 meV peaks and the qualitative magnetization, and not the 63 meV level or in-plane low-T data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3e-g, Table II
- **Would settle it:** A refit that includes the 63 meV level and reproduces both bulk directions, with the range of g over acceptable solutions.
- **Summary:** The solution misses the 63 meV level and the low-temperature in-plane magnetization.

### C-06: Magnetic CEF origin

**Check.** Data fall with Q. Below about 1.5 inverse angstrom they lie below f(Q)^2 and above 5 slightly above it; the normalization is arbitrary.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c-d
- **Summary:** Intensity falls with Q and on warming, unlike a phonon.

### C-07: Higher levels

**Claim (verbatim).** "At elevated temperatures, an additional excitation emerges near 45 meV [Fig. 3(e)], consistent with a transition from the thermally populated CEF levels in the 12-18 meV range to the level near 60 meV" (Sec. III.C, p. 5)

**Internal evidence.** 63 minus 15 to 18 meV gives about 45 to 48 meV. The Table II levels include none at 63 meV (nearest 52 and 69; C-05).

**Literature.** Not needed.

**Alternatives.** Phonons; the paper notes the Q dependence is inconclusive.

**Standard practice.** A model containing the level.

**Strongest reading.** The assignment is energetically consistent but not reproduced by the model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e, Table II
- **Would settle it:** As for C-05.
- **Summary:** The energy difference works, but the fitted scheme has no level near 60 meV.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05
- Registry changes made in this phase: none
