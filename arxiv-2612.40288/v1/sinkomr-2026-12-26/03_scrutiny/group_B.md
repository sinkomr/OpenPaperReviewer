# Phase 3: Group B, Magneto-optical measurements

### B-01: MOKE and AHE share symmetry constraints

**Check.** The polar Kerr angle at normal incidence is set by the antisymmetric optical conductivity σxy(ω), which has the symmetry of the dc Hall conductivity. The sign and size at 633 nm need not follow the dc values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Results, p. 2
- **Summary:** Standard: polar Kerr rotation and σxy transform alike.

### B-02: strong spatial inhomogeneity

**Claim (verbatim).** "T-mod MOKE response to the perpendicular magnetic field is strongly spatially inhomogeneous, with regions exhibiting distinct signs, amplitudes, and onset temperatures." (Results, p. 3; Fig. 1b–g)

**Internal evidence.** Maps at 8 K and sweeps for three spots agree. Field-odd parts, (N − S)/2 at 8 K read from Fig. 1f,g: III ≈ +1.1e-5, II ≈ −0.28e-5, I ≈ +0.05e-5 rad. The smooth sweeps show low point-to-point noise.

**Literature.** Spatial variation of bulk properties between polytypes is reported in ref. 21 [C-003].

**Alternatives.** Birefringence or offsets: the polarization is rotated over 180° and the signal is largely field-odd, which excludes them as the main source.

**Standard practice.** One crystal; no repeat thermal cycles are reported.

**Strongest reading.** As written, for the T-modulated signal.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b–g
- **Summary:** Maps and temperature sweeps show it directly, and field reversal flips the sign.

### B-03: reversal with training field

**Check.** At 8 K, III goes from +1.28 to −0.97, II from −0.24 to +0.32 and I from +0.06 to −0.045 (1e-5 rad). The reversal is clear; the magnitudes are not exactly antisymmetric.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c,d,f,g
- **Summary:** All three curves change sign between FC north and south.

### B-04: onset well below TN in all regions

**Claim (verbatim).** "Although the MOKE responses in all regions emerge well below the Néel temperature (TN ≈ 50 K)" (Results, p. 3; Fig. 1f,g)

**Internal evidence.** In Fig. 1f,g (read at 300 dpi) Spot I has a sharp feature near 50 K of about +0.10e-5 rad (north) and −0.09e-5 rad (south), larger than its 8 K value. Spot III is visibly nonzero from about 40 to 50 K under both fields.

**Literature.** TN = 50 K in ref. 19 [C-001].

**Alternatives.** A temperature-derivative signal is expected to peak where the Kerr angle changes fastest, which includes TN.

**Standard practice.** The statement should match the plotted data (P-12).

**Strongest reading.** The large low-temperature signals grow well below TN; weaker field-odd signals are present up to TN.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1f,g
- **Would settle it:** Reword, and discuss the feature at 50 K.
- **Summary:** Spot I has a field-odd peak near 50 K and Spot III is nonzero up to about 50 K.

### B-05: Spot III higher onset and amplitude

**Check.** Spot III is the largest in ZFC, FC-N and FC-S and departs from zero at higher temperature than II. The comparison with I is limited by the 50 K feature noted under B-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1e–g
- **Summary:** Spot III is largest in all three protocols and rises first.

### B-06: Mz coupling explains field reversal

**Check.** A weak canted moment tied to the Néel vector lets a 300 Oe field bias the domain population, which reverses a Kerr signal odd in L. Refs. 23–25 were checked for record only. The moment itself is not measured here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f,g
- **Summary:** Field training of altermagnetic domains through a weak moment is an ordinary mechanism and fits the data.

### B-07: opposite signs need a further degree of freedom

**Claim (verbatim).** "In contrast, the opposite MOKE responses exhibited by Spots II and III under the same training field cannot be explained by this mechanism" (Results, p. 3; Fig. 1f,g)

**Internal evidence.** II and III have opposite field-odd signals and both reverse with the field. The measured quantity is the thermally modulated rotation, ΔθK ≈ (dθK/dT)ΔT, a relation the paper does not state. Both derivatives decay to zero above TN with essentially one sign where large, so integrating from high temperature still gives opposite θK.

**Literature.** Ref. 21 [C-003] reports that stacking sequence changes anomalous Hall behaviour.

**Alternatives.** A locally pinned domain is excluded because II also reverses with field. A position-dependent sign of the Mz–L coupling, of σxy(633 nm), or of thin-film optical response from composition or stacking is not excluded; each is itself a further degree of freedom.

**Standard practice.** A static Kerr measurement at both spots would remove the derivative step (P-15).

**Strongest reading.** Something beyond a uniform training field differs between II and III. The statement does not identify it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f,g
- **Summary:** Opposite field-odd signals 66 µm apart require something that differs between the two places.

## Group B summary

- Verdicts: 6 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-07
- Registry changes made in this phase: none
