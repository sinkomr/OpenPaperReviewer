# Group B: Optical response: simulation and reflection

### B-01: Simulated circular dichroism of S pixel

**Check.** Fig. 2b reads ≈15% (L) and ≈5% (R) at 1550 nm; (15−5)/(15+5) = 0.50. This is a simulation result; mesh, geometry dimensions and material data are not given, and 1550 nm sits on a steep, spiky part of the L curve.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** Plot reads about 15% and 5% at 1550 nm, giving (15-5)/20 = 0.5.

### B-02: Simulated peak absorption of U pixel

**Check.** Fig. 2e is labelled 44% at the 1550 nm line for H. It is a simulated value; no convergence study is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Summary:** Fig. 2e is labelled 44% for H at the 1550 nm line.

### B-03: Linear visibility of simulated U pixel

**Claim (verbatim).** "yielding a linear-polarization visibility of ≈0.4 (Fig. 2e)" (Results, second paragraph; Fig. 2e)

**Internal evidence.** V = (A_H − A_V)/(A_H + A_V) = (44 − 25)/(44 + 25) = 19/69 = 0.275, from the two values printed in Fig. 2e. The measured count-rate visibility in the text is ≈0.27, which agrees with 0.275 and not with 0.4.

**Literature.** Not applicable.

**Alternatives.** Another definition, 1 − A_V/A_H = 0.43, gives ≈0.4; but the circular visibility in the same section uses (L−R)/(L+R) = 0.5, so the definitions would then differ.

**Standard practice.** One definition of visibility applied to all pixels.

**Strongest reading.** The simulation gives linear visibility ≈0.28 at 1550 nm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2e
- **Would settle it:** Correct the value or state which wavelength or quantity gives 0.4.
- **Summary:** The figure's own 44% and 25% give 0.28, not 0.4.

### B-04: Measured R and L reflection diverge

**Claim (verbatim).** "The measured curves for |R⟩ and |L⟩ diverge around 1550nm, with the |L⟩ reflection dipping significantly below |R⟩, consistent with preferential absorption of the left-handed component." (Results, first paragraph; Fig. 2c)

**Internal evidence.** The dashed (experiment) curves of Fig. 2c (R, L; S-shaped array) and of Fig. 2f (V, H; U-shaped array) coincide over 1350–1850 nm. In the embedded 1123×702 image, shifting panel c by exactly the panel spacing (312 px, equal to the offset between the frame tops) puts the R dashes on the V dashes and the L dashes on the H dashes, to about a line width (figures/fig2cf_overlay.png). Two different geometries probed in two different polarization bases should not give identical spectra, so at least one pair of measured curves is not what its label says.

**Literature.** Not applicable.

**Alternatives.** Plotting error (one data set placed in both panels) or a shared file. A real physical coincidence of four curves over 500 nm, including small shoulders, is not credible. The simulated (solid) curves in the two panels do differ.

**Standard practice.** Separate measurements show separate data (P-3).

**Strongest reading.** One of the two panels may show correct data; which one cannot be told from the paper.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Fig. 2f
- **Would settle it:** The raw reflection spectra of the S and U arrays with their references.
- **Summary:** The dashed curves of Fig. 2c reappear in Fig. 2f, labelled for a different device and basis.

### B-05: Measured spectra confirm the FDTD model (chiral)

**Claim (verbatim).** "The measured and simulated spectra show close agreement across the telecom C-band confirming that the FDTD model accurately captures the plasmonic near-field coupling mechanism" (Results, first paragraph; Fig. 2c)

**Internal evidence.** Read from Fig. 2c at 1550 nm (±3 points): measured R ≈ 38%, simulated ≈ 48%; measured L ≈ 15%, simulated ≈ 22%. Across 1580–1700 nm the simulated L curve sits up to ≈20 points above the measured one. Because the dashed curves also appear in Fig. 2f (B-04), agreement with them cannot validate this geometry.

**Literature.** Not applicable.

**Alternatives.** Even with correct data, reflection constrains total loss (gold, NbTiN, scattering), not the NbTiN near-field absorption specifically.

**Standard practice.** A residual or stated tolerance for 'close agreement', and an independent check of absorption in NbTiN.

**Strongest reading.** Simulated and plotted measured curves share a broad shape and the ordering of the two polarizations.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-04
- **Basis:** paper: Fig. 2c, 2f
- **Would settle it:** Correct measured spectra with a stated reference and a quantitative residual.
- **Summary:** Measured curves are not identifiable as this device's, and differ from simulation by about 10 points at 1550 nm.

### B-06: Measured H and V reflection separation

**Claim (verbatim).** "|H⟩ and |V⟩ exhibit a clear and sustained separation across the telecom band, with the |H⟩ reflection remaining consistently lower than |V⟩ near 1550nm" (Results, second paragraph; Fig. 2f)

**Internal evidence.** See B-04. The separation is visible in the plot, but the two curves are identical to those labelled L and R in Fig. 2c.

**Literature.** Not applicable.

**Alternatives.** One data set plotted twice.

**Standard practice.** P-3.

**Strongest reading.** Count rates (Fig. 3c) independently show H/V dependence of a U pixel; the reflection data do not add to it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Fig. 2f
- **Would settle it:** The raw spectra of the U array.
- **Summary:** Same duplication: the measured H and V curves are the measured L and R curves of Fig. 2c.

### B-07: Deviations due to fabrication imperfections

**Claim (verbatim).** "The measured and simulated spectra are in good agreement, with minor deviations attributable to fabrication imperfections such as edge roughness and dimensional tolerances" (Results, second paragraph; Fig. 2f)

**Internal evidence.** No roughness or dimension measurement and no tolerance simulation is shown.

**Literature.** None cited.

**Alternatives.** Finite collection angle, finite array area, spectral smoothing in the measurement (the simulated spikes are absent from the data), or material constants.

**Standard practice.** Tolerance analysis.

**Strongest reading.** Imperfections are one possible cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: Fig. 2f
- **Would settle it:** Simulation with SEM-measured dimensions compared with correct spectra.
- **Summary:** No measurement of roughness or dimensions, no simulation including them, and the measured curves are in question.

## Group B summary

- Verdicts: 2 Supported, 0 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-04, B-06
- Registry changes made in this phase: none
