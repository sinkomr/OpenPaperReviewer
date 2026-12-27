# Group C: Local moment under pressure (XES)

Verdicts follow the rubric. Claim text is in `02_claims_registry.md`; quoted again here for the full form.

### C-01: XES as a local-moment probe

**Check.** The exchange interaction between the 3p core hole and the 3d shell is the established origin of the Kbeta satellite [C-008, abstract], and Kbeta-IAD is a reliable spin-sensitive quantity [C-007, abstract]. The same sources warn that covalency changes it; that caution is handled in C-05 to C-07, not in this method description.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: Kbeta' satellite decreases with pressure

**Check.** The inset of Fig. 3a shows the satellite region of the spectra converging toward FeS2 with pressure, and the S/S0 points in Fig. 3b fall from near 1.0 to near 0.15. The decrease is not strictly monotonic (readings from Fig. 3b: 0.93 at 0 GPa, 1.00 at 1.8, 0.44 at 9.4 against 0.30 at 7.1) but the departures are within about 2 sigma of the plotted error bars. The XES details that the text sends to the SI are missing (Q-1), so the IAD procedure itself cannot be checked.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-03: Half at 5 GPa, 30% at 8 GPa

**Claim (verbatim).** "By 5 GPa, the local moment is already reduced to half its ambient-pressure value, and at 8 GPa it falls to 30% of its initial value, despite a robust ordered moment of 1.4 µB being maintained." (Results, p. 3; Fig. 3b)

**Internal evidence.** Values read from Fig. 3b by position against the axes (recomputed in 07_verification.md): S/S0 = 0.53 at 5.3 GPa, 0.30 at 7.1 GPa and 0.44 at 9.4 GPa, so about 0.35 at 8 GPa by interpolation. 'Half by 5 GPa' agrees; '30% at 8 GPa' agrees within the plotted error (about 0.06). No measurement lies at 8 GPa. The data are in the figure, the numbers in the text are not tabulated.

**Literature.** Kbeta-based local moment reduction with pressure is reported for BaFe2Se3 [C-006, abstract; C-004].

**Alternatives.** The numbers depend on the reference and normalization (C-07); covalency changes under compression change the IAD without a change of spin [C-007].

**Standard practice.** Quantities from a figure should be tabulated with errors (P-3).

**Strongest reading.** S/S0 is about 0.5 near 5 GPa and 0.3 to 0.4 near 7 to 8 GPa on the paper's IAD scale.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-006

### C-04: Plateau near 20% above 10 GPa

**Check.** Readings from Fig. 3b are 0.24, 0.20, 0.14 and 0.15 at 12, 14.1, 17.7 and 20.1 GPa (mean 0.18) with errors of about 0.05 to 0.07; the dashed guide is flat at 0.18. The last two points lie below the first, so the plateau is a statement of the mean within scatter, not of a flat trend.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-05: Local moment 'suppressed by nearly 80%'

**Claim (verbatim).** "the local iron magnetic moment is suppressed by nearly 80%" (Abstract; Results p. 3; Fig. 3b)

**Internal evidence.** In the abstract the 80% is set against order that is robust 'up to the onset of superconductivity'. On Fig. 3b, S/S0 is about 0.30 at 7.1 GPa and 0.44 at 9.4 GPa, i.e. a suppression of about 55 to 70% at the pressures where superconductivity and order are discussed (7.5 to 9.9 GPa). The figure reaches nearly 80% (S/S0 about 0.2 to 0.25) only at 12 GPa and above, where the paper reports no order (9.9 GPa) and no superconductivity (12 GPa). The error bar of S/S0 includes photon statistics only.

**Literature.** Zheng et al. normalised S0 to the free-ion 4 muB in the same kind of analysis on BaFe2Se3 [C-004]; the present paper does not state the absolute S0.

**Alternatives.** Pressure-driven covalency and band broadening change the IAD [C-007], so a number labelled 'moment' includes non-spin effects.

**Standard practice.** A headline number should be tied to the pressure it applies at (P-14, P-17).

**Strongest reading.** The IAD-derived S/S0 falls by about 55 to 70% by 7 to 9.4 GPa and by about 75 to 85% at 12 GPa and above.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b; Fig. 2; Fig. 4a
- **Would settle it:** A table of S/S0 with total (including systematic) errors at the pressures of the neutron and transport points.

### C-06: Pressure-induced decoupling

**Claim (verbatim).** "We observe a striking pressure-induced decoupling: while the long-range stripe-type antiferromagnetic order remains remarkably robust under pressure up to the onset of superconductivity, the local iron magnetic moment is suppressed by nearly 80%." (Abstract; Results p. 3; Fig. 3b)

**Internal evidence.** The two quantities are measured under different conditions: XES at 300 K (paramagnetic), neutrons at 10 to 20 K (ordered); different cells and media (membrane DAC with ethanol-methanol versus Paris-Edinburgh press); pressure scales that disagree (B-04). They are normalised differently (S/S0 versus muB). The layout of Fig. 3b aligns 4 muB on the left axis with S/S0 = 1.0 on the right, which is the convention of C-004, though the paper does not say it. Under that convention the local moment at 7.1 GPa (S/S0 = 0.30) is about 1.2 muB, equal to the ordered moment 1.3 muB at 7.7 GPa, so the two curves meet there instead of 'decoupling'. At 9.4 GPa the local moment (about 1.8 muB) exceeds 1.3 muB while no order is seen at 9.9 GPa.

**Literature.** In BaFe2Se3 the same group found that the ordered moment in the stripe phase 'is closer to the local moment, suggesting that most of the moment participates in the magnetic ordering' [C-004], the opposite reading.

**Alternatives.** (i) The static ordered moment is reduced from the local moment by quantum and thermal fluctuations, so a falling local moment that meets the ordered one is a normal trend; (ii) changes in covalency or screening reduce the satellite without a spin change [C-007]; (iii) the 300 K local moment is not that of the 10 K ordered state; the authors' BaFe2Se3 paper states that the local moment does not change with temperature [C-004], which would mitigate this point, but it is not shown for BaFe2S3.

**Standard practice.** A decoupling claim between two probes needs the same sample, temperature and pressure scale, and a common absolute unit (P-5, P-8, P-13).

**Strongest reading.** S/S0 falls steadily with pressure while the ordered moment stays near 1.3 to 1.4 muB until 7.7 GPa, on non-matched conditions; on the authors' own axis layout the two moments become equal near 7.7 GPa.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; Table S2; Fig. 3 caption (300 K versus below 20 K); C-004
- **Would settle it:** XES and neutron data on the same sample at the same temperature (for example XES below TN) with a stated absolute S0.

### C-07: IAD with FeS2 as S = 0 reference

**Claim (verbatim).** "The local spin state was quantified by the integrated absolute difference (IAD) method27 , using FeS2 (S = 0) as a non-magnetic reference." (Methods, p. 7)

**Internal evidence.** The reference is FeS2 (pyrite-type, octahedral low-spin Fe2+ with S2 dimers) whereas Fe in BaFe2S3 is tetrahedral with S2-. The IAD window, normalization, energy alignment and handling of the main-line changes are not given: the main text refers the 'further experimental details' to the SI, which has no XES section. Error bars are photon statistics only (Fig. 3 caption).

**Literature.** IAD relative to a spin-zero reference is the standard way to extract a relative spin (precedent for Invar and FeS under pressure [C-011, C-019]). The same literature states that covalency strongly influences the Kbeta line and asks for caution in reading changes as spin changes without a careful line-shape analysis [C-007, abstract].

**Alternatives.** Pressure-induced covalency and metallization alter the IAD without a spin change, and a reference with a different Fe coordination mixes ligand-field effects into S/S0.

**Standard practice.** The reference should match the coordination and covalency of the sample, or the covalency effect should be bounded; the window and procedure should be reproducible (P-5, P-9, P-26).

**Strongest reading.** IAD against FeS2 gives a relative measure of the spin-sensitive Kbeta' weight whose conversion to a local moment is not calibrated for this system.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods p. 7; Fig. 3 caption; SI has no XES section; C-007; C-011
- **Would settle it:** The missing XES section with window, normalization and a check using a tetrahedral Fe2+ sulfide of known spin, or a multiplet calculation.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-06 feed F-01
- Registry changes made in this phase: A-02 and F-07 were set to non-headline in the registry because neither the title nor the abstract depends on them (the registry defines headline claims as those the title and abstract depend on); no splits or merges
