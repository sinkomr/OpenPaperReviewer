# Group D: SLD values

### D-01: nuclear SLD values

**Check.** Table S2 and Fig. 3a give 7.139 and 4.630 ×1e-6 Å⁻², with intervals below 0.15, and a monotonic sequence 7.139, 6.564, 5.597, 4.630. Values are conditional on the slab model and nominal compositions.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fitted values are as stated and monotonic.

### D-02: approximately linear in Co content

**Claim (verbatim).** "Across the series, the nuclear SLD of the FeCoAlZr alloy decreases approximately linearly" (Abstract)

**Internal evidence.** A line through the four points against nominal Co has slope −0.074×1e-6 Å⁻² per at.% with residuals −0.04, +0.12, −0.11, +0.03×1e-6 Å⁻², so a line is a fair description of the fitted numbers. The compositions are not measured: §2.1 says only that deposition rates were adjusted. Dividing nSLD by the mean scattering length of each nominal composition (b = 8.23, 7.53, 6.84, 5.79 fm) gives number densities of 0.087, 0.087, 0.082, 0.080 Å⁻³.

**Literature.** Tabulated values: b(Fe) = 9.45 fm, b(Co) = 2.49 fm, and Co is denser in atoms than Fe (0.0909 against 0.0849 Å⁻³) [C-005].

**Alternatives.** The 8% fall in apparent number density toward Co-rich alloys could be composition off nominal (for example more Al or Co than intended), a real density change in the amorphous alloy, or model bias. The paper excludes none.

**Standard practice.** Measured composition (RBS, XPS depth profile, EDS or ICP) for a composition law (P-27, P-4).

**Strongest reading.** nSLD falls monotonically, roughly linearly, with intended Co content in these four samples.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §2.1, Table S2; C-005
- **Would settle it:** Independent composition analysis of the four films.
- **Summary:** The composition axis is nominal and the implied densities have an unexplained trend.

### D-03: consistent with Fe to Co substitution

**Claim (verbatim).** "consistent with the substitution of Fe by Co lowering the average nuclear scattering length of the alloy" (§3.2)

**Internal evidence.** b falls by 30% from Fe80Co10 to Fe45Co45 (8.23 to 5.79 fm) while the fitted nSLD falls by 35%.

**Literature.** Elemental densities would raise, not lower, the number density with Co [C-005].

**Alternatives.** Composition error, density change or fit bias make up the difference.

**Standard practice.** Compare the measured nSLD with b times a measured density (P-17).

**Strongest reading.** Substitution of Fe by Co accounts for most of the decrease.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.2, Table S2; C-005
- **Would settle it:** Measured composition and mass density.
- **Summary:** Scattering length explains most, not all, of the fall.

### D-04: magnetic SLD 4.3–4.5 across the series

**Claim (verbatim).** "while the magnetic SLD is approximately 4.3–4.5 × 10−6 Å−2" (Abstract)

**Internal evidence.** Table S2: 4.34, 3.46, 4.47, 4.43 ×1e-6 Å⁻². Three of four samples lie in the range; Fe70 is 20% lower. The abstract states the range for the series without the exception, which §3.2 and §4 do state.

**Literature.** No citation needed.

**Alternatives.** See D-05.

**Standard practice.** Give all four values where the series is summarised (P-16, P-22).

**Strongest reading.** mSLD is 4.3–4.5e-6 Å⁻² for Fe80, Fe60 and Fe45, and 3.46e-6 Å⁻² for Fe70.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Abstract, §3.2, Table S2
- **Would settle it:** A repeat or replacement Fe70 sample with matched thickness.
- **Summary:** The abstract's range leaves out one of the four samples.

### D-05: Fe70 deficit is a finite-size effect

**Claim (verbatim).** "The reduced magnetic SLD of the Fe70 Co20 Al8 Zr2 alloy is attributed to a finite-size effect (e.g., Kurichenko et al., 2026) rather than an intrinsic change in the magnetic properties of the alloy" (SI S5.2)

**Internal evidence.** The only argument is a thinner fitted magnetic layer: 27.14 +0.38 −8.27 Å, against 32.60 +0.47 −6.98 (Fe60), whose intervals overlap. Including interface slabs the layers are 34.4 and 40.7 Å. No thickness series or temperature dependence is given.

**Literature.** Kurichenko et al. show thickness-dependent moment and ordering temperature for Co70Zr30 layers [C-001], a different alloy; that makes the explanation possible, not established here.

**Alternatives.** Composition off nominal, a different density or interface, incomplete saturation, or a fit degeneracy between thickness and moment. None is excluded.

**Standard practice.** A thickness series at this composition, or M(H,T) measurements (P-8).

**Strongest reading.** A finite-size effect is one possible explanation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI S5.2, Table S2; C-001
- **Would settle it:** Grow Fe70Co20 at the thickness of the others, or a thickness series with magnetometry.
- **Summary:** One sample with overlapping thickness uncertainties cannot establish the cause, yet it is set aside on this basis.

### D-06: constant mSLD, linear nSLD approximation

**Check.** Offered as a first-order approximation "for practical purposes". The dashed lines in Fig. 3a pass close to the three matched samples; Fe70 is marked as an exception. The caveats of D-02 and D-04 apply.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A stated approximation that describes three samples.

### D-07: spin-dependent SLD ranges

**Check.** Fig. 3b is nSLD ± 4.4e-6 Å⁻², and the caption says the shaded regions are model-based estimates.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic of a stated approximation.

### D-08: largely independent control by composition

**Claim (verbatim).** "These results demonstrate that the nuclear and magnetic contributions can be controlled largely independently, with composition primarily tuning the nuclear SLD" (Abstract; Highlights)

**Internal evidence.** Changing Fe:Co moves nSLD by 2.5×1e-6 Å⁻² while mSLD stays within 0.14 in three samples (0.9 lower in the fourth). One composition variable traces one curve in the nSLD–mSLD plane: it tunes nSLD at nearly fixed mSLD and cannot set the two separately. Field control of mSLD was not measured, which the paper says. §4 states the narrower form (compositional control of nSLD, mSLD largely preserved, independent control only possible in principle); the Highlights and §3.2 claim independent control from composition.

**Literature.** No citation needed.

**Alternatives.** The Fe70 point shows mSLD can also change for reasons not controlled here.

**Standard practice.** A second independent variable demonstrated (field series, or Al/Zr fraction) for two-dimensional control (P-12, P-14).

**Strongest reading.** Fe:Co ratio tunes nSLD strongly while mSLD stays roughly constant in three of four samples.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §3.2, Fig. 3
- **Would settle it:** A field series on one sample, or a composition variable that changes mSLD at fixed nSLD.
- **Summary:** Only nSLD was tuned; independent control of mSLD is expected from physics but not shown.

### D-09: field control in principle

**Check.** By Eq. 1 mSLD scales with magnetisation; the paper says no unsaturated measurement was made. Below saturation, domains would add off-specular and spin-flip scattering, so the usable range depends on the reversal mechanism.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Hedged statement that follows from Eq. 1.

## Group D summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-04, D-06, D-08
- Registry changes made in this phase: none
