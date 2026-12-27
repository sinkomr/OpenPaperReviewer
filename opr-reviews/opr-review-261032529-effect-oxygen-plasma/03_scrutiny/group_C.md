# Group C: Normal-state transport

Re-read: Sec. II.B.2, III.B.1, IV.B; Table I.

### C-01: Resistivity rises by 21% (dc) and 25% (optical)

**Claim (verbatim).** "The normal-state resistivity rises by 21% (dc) and 25% (optical) with the plasma dose" (Abstract; Sec. III.B.1; Table I; Sec. V)

**Internal evidence.** Recomputed from Table I: 537 → 648 µΩ cm is +20.7%, and 213.2 → 266.9 µΩ cm is +25.2%. Both agree with the text, and both rise monotonically. The paper does not say which thickness converts the wire resistance to ρdc (P-21). For current densities it uses the total XRR thickness, oxide included. If ρdc uses the same total thickness, the sheet resistance ρdc/d is 471, 502, 499 and 502 Ω/sq. That is a 6.5% rise, all within the first 20 s and flat afterwards. Most of the 20.7% would then come from counting the growing (dielectric) oxide as conducting thickness, not from a change of the NbN. The optical model likewise "treats the NbN layer as one homogeneous medium of the XRR thickness" (Sec. IV.B, [23]), so the same normalization question applies to ρopt, whose fit cannot be examined [C-011]. No uncertainties are given for ρ.

**Literature.** ρopt, N and µ are from the unpublished [23] [C-011].

**Alternatives.** Normalization to a growing total thickness that includes the non-conducting oxide. Nothing in the paper excludes this, because the thickness used is not stated.

**Standard practice.** State the conversion and the thickness of the conducting layer, and report sheet resistance alongside resistivity (P-21, P-38).

**Strongest reading.** The resistivity, computed with an unstated thickness, rises by 21% (dc), and the optical resistivity from [23] by 25%. If the total XRR thickness was used, the measured sheet resistance rises by only about 7%, and the additional scattering attributed to the plasma is correspondingly smaller.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; Sec. III.A.1; Sec. III.B.2 (thickness used for Jsw); Sec. IV.B; C-011
- **Would settle it:** the measured wire resistances (or sheet resistances) and the thickness used for ρdc.

### C-02: Tc and transition width unchanged

**Claim (verbatim).** "The critical temperature lies within a narrow band of 11.7–12.2 K for all four samples and shows no degradation with the plasma duration. The transition width remains essentially unchanged at ∆Tc ≈ 0.94 K." (Sec. III.B.1, Table I)

**Internal evidence.** Tc = 12.13, 11.77, 12.19, 11.77 K. There is no monotonic trend, but B_20s and D_60s lie 0.36 K below A_0s, against a stated measurement accuracy of 0.01 K (P-14). ΔTc = 0.93–0.98 K, essentially constant. With one chip per dose (P-43) and no untreated replicate wire, the 0.36 K offsets cannot be assigned to scatter or to dose. The only other untreated film, the Hall bar of Appendix A, has Tc = 11.55 K, 0.6 K below A_0s. This shows that untreated films from the process differ by at least ~0.6 K, so dose effects of a few tenths of a kelvin cannot be resolved. The R(T) curves themselves are not shown (P-19).

**Alternatives.** A small Tc reduction hidden in chip-to-chip scatter.

**Standard practice.** Several chips per dose, or treatment of parts of one chip, with Tc uncertainties.

**Strongest reading.** There is no systematic Tc change larger than the ~0.4–0.6 K chip-to-chip scatter, and the transition width is unchanged.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; Appendix A (Hall bar Tc 11.55 K)
- **Would settle it:** Tc of several untreated and treated wires from the same chip or deposition.

### C-03: ρdc/ρopt = 2.49 ± 0.06

**Check.** Recomputed from Table I: 2.519, 2.469, 2.537, 2.428, with mean 2.488 and sample standard deviation 0.049. This agrees with 2.49 ± 0.06 within rounding.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-04: Fabrication contributions do not change; the effect is in the material

**Claim (verbatim).** "Their constancy shows that they do not change with the O2 exposure. The dose effect resides in the material alone." (Sec. IV.B)

**Internal evidence.** The ratio is constant to ±2% (C-03), so whatever separates ρdc from ρopt scales with ρopt. Two caveats. First, if both resistivities are normalized to the same XRR thickness, the thickness cancels in the ratio, so the constancy tests nothing about thickness. Second, etch times differ, 49 s for A_0s against 70–80 s for the treated chips (Sec. II.A). Edge damage scaling the same way in all chips is not shown independently. Constancy of a ratio of four values, each from one chip, limits but does not exclude dose-correlated fabrication effects of a few percent. The supporting pre-treatment ellipsometry is in [23] [C-011].

**Strongest reading.** Fabrication-related contributions to ρdc relative to ρopt do not vary by more than a few percent between chips.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; Sec. II.A (etch times); C-011
- **Would settle it:** dc resistivity of unpatterned films (van der Pauw) before and after treatment.

### C-05: Predicted Tc shift of about 0.06 K

**Claim (verbatim).** "Extrapolating that suppression to the 20.7% increase observed here predicts a shift of about 0.06 K, well below the sample-to-sample scatter." (Sec. IV.B)

**Internal evidence.** The input given is "a resistivity increase by nearly an order of magnitude lowers it from 11.7 to 5.4 K [21]", a 6.3 K drop. A linear extrapolation in relative resistivity gives 6.3 K × 0.207/8 ≈ 0.16 K for an eightfold increase. A logarithmic one gives 6.3 K × ln 1.207/ln 9 ≈ 0.54 K. Neither yields 0.06 K, and the paper does not show its calculation. The logarithmic estimate equals the ≥0.5 K endpoint shift that Sec. IV.C argues cannot come from homogeneous disorder.

**Literature.** The abstract of [21] concerns grain-boundary scattering in sputtered NbN and does not give the Tc and resistivity values [C-007]. The full text could not be opened.

**Alternatives.** Any monotonic Tc(ρ) relation. The outcome depends on the assumed functional form.

**Strongest reading.** Homogeneous disorder of this size would shift Tc by between about 0.1 and 0.5 K, depending on the extrapolation. The 0.06 K value is not reproducible from the information given.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B; C-007
- **Would settle it:** the calculation and the data of [21] used for it.

### C-06: RRR shift predicted; mechanism unchanged

**Claim (verbatim).** "The measured resistivity increase of 20.7% predicts RRR ≈ 0.92, in agreement with the observed values. The plasma treatment adds elastic scattering but does not change the transport mechanism." (Sec. IV.B)

**Internal evidence.** Recomputed: (0.904 + 0.207)/(1 + 0.207) = 0.920, so the arithmetic holds. RRR is independent of the thickness normalization. A temperature-independent added resistivity has to be added to the measured sheet resistance, and if that rose by only ~6.5% (C-01) the prediction is 0.910. The observed values (0.921, 0.918, 0.916) are not ordered with dose, while ρ rises monotonically, and they carry no uncertainty. The negative TCR is retained in all samples, which supports an unchanged transport regime.

**Strongest reading.** The transport regime (negative TCR, single-step transition) is unchanged. The quantitative RRR agreement depends on the unstated normalization (C-01).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Table I; Sec. IV.B
- **Would settle it:** RRR uncertainties and the sheet resistances.

### C-07: Grains well connected; boundary oxide a series resistance

**Claim (verbatim).** "The grains in our films are therefore well connected, and the boundary oxide adds a series resistance rather than isolating them." (Sec. IV.B)

**Internal evidence.** The argument rests on an 8–11% resistivity rise from 300 K to Tc and a single-step transition. On the paper's own reading, ρdc/ρopt = 2.49 means that about 60% of the dc resistivity comes from contributions absent in the optical response (grain boundaries and fabrication), which sits uneasily with "That contribution is moderate". A single-step transition is consistent with well-coupled grains but does not test it quantitatively.

**Literature.** [21], [30], [45] are cited for granular transport. Only the abstract of [21] was read [C-007]. It attributes the negative TCR to grain-boundary scattering, consistent with the paper's framework.

**Strongest reading.** Transport is grain-boundary-affected but the film superconducts in a single step. "Well connected" is a qualitative reading.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. IV.B; Table I; C-007
- **Would settle it:** a fit of ρ(T) to a grain-boundary transport model, or the temperature dependence of the critical current across boundaries.

## Group C summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (D-06), C-05 (E-04)
- Registry changes made in this phase: none
