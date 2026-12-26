# Group E: Conduction-band response and its dependence on stoichiometry

Passages re-read: Sec. II (fluences), Sec. III pp. 4–5; Fig. 3c, d, g, h and Fig. 4c, d (400-dpi crops). Peak ΔI/I0 values read from the crops (±5 percentage points): Fig. 3, E2 (blue) / E1 (black) peaks: as-grown FM 40 / 65 %, H-FM 20 / 33 %, as-grown AFM 40 / 55 %, H-AFM 130 / 65 %. Fig. 4c: E1 ≈45 % for both FM spectra, E2 ≈45 % (as-grown) and ≈30 % (hydrogenated). Fig. 4d: E1 ≈50 % for both, E2 ≈55–70 % (as-grown) and ≈140–160 % (hydrogenated). The denominator I0 above EF is not defined (the caption's I0, the equilibrium EDC, is close to zero at 0.6 eV above EF), and the as-grown fluence is not stated.

### E-01: FM conduction-band weight halves

**Claim (verbatim).** "In the FM sample, hydrogenation leads to the decrease of spectral weight at E2 by half relative to the as-grown sample." (p. 4)

**Internal evidence.** Fig. 4c shows E2 falling from ≈45 % to ≈30 %, a decrease of ≈1/3 (±0.15), not half, with E1 equal in both curves. Fig. 3c, d show E2 falling from 40 % to 20 %, which is half, but E1 falls by the same factor (65 → 33 %), so E2/E1 is 0.62 before and 0.61 after: the whole transient signal scales down, not the conduction band alone. The two figures thus disagree on whether the change is specific to E2, and Fig. 4c appears to be scaled to E1 in a way that is not stated. The hydrogenated sample was measured at 20 µJ/cm²; if the as-grown one was measured at 400 µJ/cm², a smaller transient signal is expected from the fluence alone (P-7, P-25).

**Literature.** Transient amplitudes in trARPES depend on absorbed fluence and photovoltage shifts [C-009].

**Alternatives.** Fluence difference; different I0 normalization; sample-to-sample variation (n = 1); different absorption at 1.55 eV.

**Standard practice.** Equal, stated fluence; a defined normalization; the E2/E1 ratio or absolute counts (P-10, P-25).

**Strongest reading.** Relative to E1, the E2 transient signal of the hydrogenated FM sample is ≈1/3 lower in Fig. 4c; in Fig. 3 both E1 and E2 halve together.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, d; paper: Fig. 4c; paper: Sec. II (fluence); C-009
- **Would settle it:** both FM samples measured at one stated fluence, with the normalization of ΔI/I0 defined and E2/E1 reported.
- **Summary:** Fig. 4c shows ≈1/3 less E2 weight; Fig. 3 shows E1 and E2 halving together, so CB specificity is not shown.

### E-02: AFM conduction-band weight triples

**Claim (verbatim).** "At a striking contrast, in the AFM case the effect is reversed and more pronounced, showing three times higher gain upon hydrogenation." (p. 4)

**Internal evidence.** Fig. 4d: E2 ≈60 → ≈150 % (×2.5 ± 0.4) with E1 unchanged; Fig. 3g, h: E2 40 → 130 % (×3.2) while E1 goes 55 → 65 % (×1.2), so E2/E1 rises ×2.7. Both figures agree that the gain is specific to E2 and about threefold, and it cannot come from a global scaling of the signal. If the as-grown sample was measured at the higher fluence, the lower fluence of the hydrogenated measurement would work against the observed gain. Single measurements; I0 undefined.

**Literature.** [C-009] as above.

**Alternatives.** A change in optical absorption or in relaxation pathways would also increase the CB population; this affects what the gain means (E-04), not whether it is there.

**Standard practice.** Replication on a second cleave would be good to have; the effect is large compared with the noise in Fig. 3h.

**Strongest reading.** In this pair, the E2 transient signal relative to E1 is ≈2.5–3 times larger after hydrogenation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g, h; paper: Fig. 4d
- **Summary:** Both figures show an E2-specific, about threefold gain in the AFM sample.

### E-03: stoichiometry-dependent conduction-band response (abstract)

**Claim (verbatim).** "the conduction band exhibits a striking stoichiometry-dependent response." (Abstract)

**Internal evidence.** The comparison is one FM crystal (Mn0.93Sb2.07Te4) against one AFM crystal (Mn0.77Sb2.25Te4). They differ in composition, but also in hydrogenation time (46 h vs 93 h, A-01), and possibly in measurement fluence (D-09). The AFM gain is robust (E-02); the FM decrease is not shown to be specific to the conduction band (E-01). With two compositions, one sample each, composition cannot be separated from dose.

**Literature.** [18] reports that hydrogenation in MST is self-limiting [C-001], which would make dose matter less if both samples saturated, but saturation is assumed (D-11), not shown.

**Alternatives.** Dose dependence; fluence; sample-to-sample variation.

**Standard practice.** Both compositions hydrogenated for equal times, or each at several times; more than one crystal per composition (P-7, P-20).

**Strongest reading.** The two hydrogenated samples, which differ in composition and in hydrogenation time, show different conduction-band transients: a large, specific gain in AFM and a smaller, normalization-dependent loss in FM.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01, E-05
- **Basis:** paper: Sec. II (compositions and dosing times); paper: Figs. 3, 4c, d; C-001
- **Would settle it:** the two compositions hydrogenated for the same time and measured at the same fluence.
- **Summary:** A different response in two samples is shown; attribution to stoichiometry is confounded by a twofold dose difference.

### E-04: the transient changes indicate a change in the number of states

**Claim (verbatim).** "Such effects in the unoccupied states indicate a change in the number of states around the conduction band minimum, similar to what is observed in the valence band." (p. 4)

**Internal evidence.** ΔI/I0 at E2 measures the transient population times matrix elements, at the delay where it is largest. The population depends on optical absorption at 1.55 eV, on how fast electrons arrive and leave (the E2 decay time changes too, D-09), and on photovoltage shifts; the number of states is one factor among several. No analysis separates them.

**Literature.** [C-009] for what sets transient intensity in trARPES.

**Alternatives.** Changed absorption; changed relaxation rates; changed matrix elements; fluence.

**Standard practice.** Compare the energy-integrated, time-integrated population, or model population against DOS; equal fluence.

**Strongest reading.** Hydrogenation changes the transient conduction-band population at its maximum.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, d; paper: Fig. 3; C-009
- **Would settle it:** a fluence series on both samples showing whether the E2 population scales with absorbed photons in the same way before and after hydrogenation.
- **Summary:** A change in transient population is not shown to be a change in the density of states.

### E-05: the only distinction between the as-grown samples is stoichiometry

**Claim (verbatim).** "Since both measurements where performed in the paramagnetic phase, where no spin-split bands are expected, the only distinction between the two as-grown samples is their stoichiometry, and consequently the concentration of their intrinsic defects." (p. 5)

**Internal evidence.** For the as-grown crystals, composition (and what follows from it: defects, hole density) is the stated difference; measuring at 130 K above the ordering temperatures is reasonable. But the argument is used to explain the different response to hydrogenation, and for that comparison the samples also differ in hydrogenation time (A-01) and possibly in fluence (D-09), which the sentence leaves out.

**Literature.** Not needed.

**Alternatives.** Dose; fluence; crystal-to-crystal variation.

**Standard practice.** As under E-03.

**Strongest reading.** The as-grown samples differ in composition, and both were measured in the paramagnetic phase.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II (46 h vs 93 h); paper: p. 5
- **Would settle it:** equal dosing times, or stating the dose as a second variable.
- **Summary:** True of the as-grown crystals, but the hydrogenation comparison also differs in dose.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-03 (G-06, G-08, G-11), E-04 (G-04, G-10)
- Registry changes made in this phase: none
