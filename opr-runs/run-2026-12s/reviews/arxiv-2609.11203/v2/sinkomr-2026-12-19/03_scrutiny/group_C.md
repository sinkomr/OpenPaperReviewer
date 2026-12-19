# Group C: Transport, photoconductivity and XAS

### C-01: Semiconducting R(T)

**Check.** Fig. 4a: R rises from ≈ 2.5 MΩ at 270 K to ≈ 13.6 MΩ at 45 K; the paper cites [52] for semiconducting transport in CrPS4. The range of change (about a factor of 5) is small for a 1.3 eV gap, suggesting extrinsic or contact-influenced conduction; the claim itself, a semiconducting-type increase on cooling, holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** R increases on cooling as in a semiconductor.

### C-02: Two anomalies in R(T)

**Claim (verbatim).** "it shows two anomalies: one at T*, below which it showed a sudden rise and the second one at TN, below which the resistance becomes temperature-independent." (p. 9)

**Internal evidence.** Fig. 4a (read from the 300 dpi crop): between ≈ 140 and ≈ 112 K R is flat at ≈ 8.6 MΩ; below ≈ 112 K it rises smoothly by ≈ 5 MΩ to ≈ 13.6 MΩ at ≈ 48 K and is then flat to 4 K. The T* marker is at ≈ 133 K (± 5 K). The rise is gradual over ≈ 60 K, not "sudden". Methods give 300 K to 4 K, the plot ends at ≈ 272 K with noise at 230-250 K. At 0.1 µA and 13.6 MΩ the voltage is 1.36 V; whether the low-temperature plateau is a sample property or a compliance, leakage or contact limit is not tested (no I-V check at this current, no contact description, sample size not given) (P-32).

**Alternatives.** A voltage-compliance or leakage floor; a contact contribution in series; one cooling run only (P-20).

**Strongest reading.** R(T) has a plateau near 110-140 K, then a smooth rise, then saturation below ≈ 48 K, in one sample on one cooling run.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** R(T) on a second sample with stated contacts, upon warming and cooling, with an I-V check at 4 K.
- **Summary:** the features exist but the rise is gradual and the low-temperature plateau is not shown to be intrinsic.

### C-03: Photoconductivity "sudden drop"

**Claim (verbatim).** "The photoconductivity with temperature also shows a sudden drop around T*" (p. 15)

**Internal evidence.** Fig. 4b has 12 points (5, 10, 20, 30, 40, 50, 70, 100, 150, 200, 250, 300 K). OFF-ON current at -10 V: 4.6×10⁻⁵ A (150 K), 3.1×10⁻⁵ (100 K), 1.9×10⁻⁵ (70 K), 1.45×10⁻⁵ (50 K): a decline by a factor of 3 over 100 K, smooth, starting from a broad maximum at 150-200 K; the T* marker is at ≈ 148 K here against 133 K in Fig. 4a and 120 K in the text. No data between 100 and 150 K. The curve in the figure is a drawn guide through the points. The measurement is two-probe from I-V curves that are strongly non-linear and asymmetric (Fig. S7a,b), so contact barriers contribute.

**Strongest reading.** The photocurrent at -10 V declines gradually below a maximum at 150-200 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, Fig. S7
- **Would settle it:** photocurrent at 5-10 K steps from 80 to 180 K, with a four-probe or bias-independent photoresponse.
- **Summary:** the photocurrent falls on cooling, gradually, and its change cannot be placed at T*.

### C-04: Transport changes at T* (headline)

**Claim (verbatim).** "both the electrical transport ... also change significantly at T*" (abstract)

**Internal evidence.** The kink and plateau of R(T) near 110-140 K (Fig. 4a, C-02) lies at the range the paper calls T* (120-140 K in the introduction). The anomaly is clear on the plotted run; one sample, one cooling curve.

**Alternatives.** Contact or measurement artefacts (C-02); the shape is not characteristic of a particular transport mechanism and no model is fitted.

**Strongest reading.** R(T) of one CrPS4 crystal shows a slope change at 110-140 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** R(T) shows a slope change at 110-140 K, the range called T*.

### C-05: Optoelectronic response changes at T* (headline)

**Claim (verbatim).** "both ... optoelectronic response also change significantly at T*" (abstract)

**Internal evidence.** C-03: the photocurrent maximum is at 150-200 K, the decline is gradual to 50 K, there are no points between 100 and 150 K, and the measurement is two-probe with non-linear contacts. The change does not locate at 120 K. A photocurrent also depends on absorption, carrier lifetime (Kim et al. report lifetimes that change with temperature [C-001]) and contact barriers, none of which is separated.

**Strongest reading.** The photocurrent at -10 V varies with temperature, peaking at 150-200 K and decreasing below; no feature is localized at 120 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, Fig. S7; C-001
- **Would settle it:** a denser photoconductivity series between 80 and 180 K with a four-probe geometry and constant absorbed power.
- **Summary:** the photocurrent changes with temperature but not demonstrably at T*.

### C-06: Octahedral distortion changes hopping

**Check.** No Cr-S-Cr bond length or angle is measured at any temperature; the statement is asserted without evidence. The argument would also apply to any lattice response, not specifically to a CrS6 distortion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** the mechanism rests on a distortion that is not measured.

### C-07: Spin-dependent scattering below TN

**Check.** Reduction of spin-disorder scattering on ordering is a standard mechanism for metals; the sample is a semiconductor with R of MΩ, where saturation below TN is more usually a leakage or contact limit or a change of hopping regime. The paper applies no test (magnetoresistance, a second contact configuration, I-V linearity) (P-32).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** asserted for a semiconductor with no test separating it from a measurement limit.

### C-08: Cr L-edge XAS modification

**Check.** Fig. S8: two curves, room temperature and "LT"; the paper says "it was expected that the temperature reached at the sample would be ~ 100 K" (p. 22), so the sample temperature is not measured. Differences: a shoulder near 589-591 eV and the 2p1/2 height (a few percent of the peak). No normalization, no difference spectrum and no repeat; a TEY spectrum at two temperatures also differs through surface charging and normalization. "Subtle but observable" is the paper's own wording; the observation is small differences between two curves; "reveals the modification in the local ligand field" is the general reading of any L-edge change [C-008, abstract and searched passages: a 5 K, field-dependent XAS/XMCD study that names crystal-field, charge-transfer, multiplet and core-hole effects as shaping the L-edge and has no temperature series].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S8, p. 22
- **Summary:** small line-shape differences between two curves, one at an unmeasured temperature.

### C-09: XAS "confirms" local distortion

**Claim (verbatim).** "This modification at the Cr L-edge with temperature confirms local structural distortion in the CrS6 octahedra in CrPS4." (p. 22)

**Internal evidence.** Two temperatures (room temperature and "~100 K") straddle T* but cannot locate it or show that the change begins there; the lower temperature is also below any 120-140 K scale and below TN-related effects only if the sample reached 100 K. The attribution to octahedral distortion has no multiplet calculation (the paper cites the CTM4XAS program [61] but shows no simulation), and the same L-edge changes arise from temperature-dependent broadening and charge-transfer terms (p. 15 lists several). It is the only attempt at a local structural probe in the paper.

**Strongest reading.** The Cr L-edge differs slightly between room temperature and about 100 K; the cause is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S8, p. 22
- **Would settle it:** Cr L-edge spectra at 6-8 temperatures between 40 and 200 K with a CTM4XAS simulation for the distortion.
- **Summary:** two spectra with a small difference do not confirm a local distortion.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-08
- Registry changes made in this phase: none
