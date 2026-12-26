# Group C: defect density and thickness

### C-01: faster decay in the S2 thick flake

**Check.** Refit of Fig. 3b gives 91 ± 8 ns (n = 1.18 ± 0.18, reduced χ² 4.1). The authors' dose study gives about 84 ± 9 ns for a 20 nm flake at the same dose [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced by refit and by a second data set.

### C-02: cause of the faster decay

**Check.** T2 falls with neutron dose [C-002], and dark electron spins have been identified as a decoherence source in this material [C-004]. The EPR identifications in refs. [41], [42] were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Dose dependence and earlier work support irradiation defects as the channel.

### C-03: twofold longer T2 in the S2 few-layer flake

**Claim (verbatim).** Registry C-03 (p. 4).

**Internal evidence.** Fig. 3b shows clearly separated decays. Refit: 177 ± 12 ns (n = 1.52 ± 0.19). Ratio 177/92 = 1.9 ± 0.2.

**Literature.** The thick-flake reference value is consistent with [C-002].

**Alternatives.** Flake-to-flake variation: the number of flakes or spots is not stated (P-7). The size of the effect makes fit noise an unlikely cause.

**Standard practice.** Several flakes would show the spread; useful, not needed for the statement about this flake.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A clear twofold difference between the two flakes measured.

### C-04: extracted electron-spin rates

**Claim (verbatim).** Registry C-04 (p. 4).

**Internal evidence.** 1/92 − 1/220 ns gives (158 ns)^-1 and 1/177 − 1/220 gives (906 ns)^-1. The intervals follow from the T2 uncertainties alone: the few-layer one is reproduced (+298/−195 ns); the bulk-like one recomputes as +22/−20 ns against the quoted +20/−30 ns. Recomputed with other nuclear rates:

| Γ2,n^-1 (ns) | bulk-like Γ2,e^-1 (ns) | few-layer Γ2,e^-1 (ns) | ratio of rates |
|---|---|---|---|
| 194 | 175 | 2020 | 11.5 |
| 205 | 167 | 1300 | 7.8 |
| 220 | 158 | 906 | 5.7 |
| 240 | 149 | 674 | 4.5 |

**Literature.** 220 ns is a computed low-field value; the same work quotes a plateau of about 200 ns and lists 205 ns measured in h10B15N [C-003].

**Alternatives.** The few-layer flake's T1 term (up to about 0.4 µs^-1) is not subtracted.

**Standard practice.** State the uncertainty of Γ2,n and carry it through (P-10).

**Strongest reading.** Γ2,e is about (160 ns)^-1 in the thick flake and several times smaller in the thin one; the thin-flake value is uncertain by a factor of about two or more.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b, p. 4; C-003
- **Would settle it:** A measured Γ2,n for the same isotope composition and field, with its uncertainty propagated.
- **Summary:** The reduction is robust; the few-layer value and its error bar depend strongly on the assumed nuclear rate.

### C-05: thinning enhances coherence in high-density samples

**Claim (verbatim).** Registry C-05 (abstract).

**Internal evidence.** C-03 shows one pair with a twofold gain. The S2 thick flake is limited mainly by irradiation-induced electron spins (C-02), and the thin flake's T2 is near the nuclear limit, so the gain is a loss of electron-spin noise whatever produces that loss.

**Literature.** A thickness-dependent loss of nearby charged defects was used to explain the vanishing E splitting in thin flakes [C-001], which is consistent with a finite-bath picture.

**Alternatives.** A different paramagnetic defect density or charge state in the thin flake (near-surface band bending, exfoliation) would also suppress the channel; the claim as quoted covers these, though the geometric explanation does not (C-09).

**Standard practice.** Replicate flakes and a thickness series (P-3, P-7) are absent.

**Strongest reading.** In the pair measured, the thin flake's coherence is longer because the electron-spin contribution is smaller. "Can" asks only for one instance.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** One clear instance, with electron-spin noise as the only channel large enough to have changed.

### C-09: finite-volume explanation

**Claim (verbatim).** "As a result, fewer electron spins contribute to the magnetic noise experienced by the VB− center, leading to a reduced electron-spin-induced decoherence rate." (p. 4)

**Internal evidence.** Geometry and the gCCE curves show that a slab holds fewer bath spins near the defect. The assumption that the density is unchanged on thinning is stated as "expected", not measured.

**Literature.** Ref. [18] uses the same geometric argument for charges [C-001].

**Alternatives.** Lower density or changed charge state of paramagnetic defects near surfaces; nothing excludes it (P-3).

**Standard practice.** A thickness series compared with the predicted curve.

**Strongest reading.** The finite bath is sufficient to explain a reduction of this order; its being the only cause is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 3d
- **Would settle it:** T2 against thickness across several flakes of one crystal.
- **Summary:** Plausible and sufficient, with the key assumption of unchanged defect density untested.

### C-06: onset thickness in the simulations

**Claim (verbatim).** Registry C-06 (p. 4).

**Internal evidence.** Marker positions of Fig. 3d were read from the vector graphics. With 2r3D = 2ρ^(-1/3) and 0.333 nm per layer, the rate at 2r3D is already only 55% (ρ = 3.2, 7 and 10 ×10^19 cm^-3) or 62% (1×10^19) of the value at 45 layers. The curves start falling at thicknesses several times 2r3D.

**Literature.** Simulation details are in an SI that is not available.

**Alternatives.** Not applicable.

**Standard practice.** State the onset criterion.

**Strongest reading.** The thickness at which Γ2,e falls scales roughly as ρ^(-1/3); by 2r3D it has already fallen by about 40%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d, p. 4
- **Would settle it:** The computed rates tabulated to thicker slabs, with a stated onset criterion.
- **Summary:** The plotted curves are well below their thick-slab values already at 2r3D.

### C-07: nuclear rate unchanged above a monolayer

**Check.** Fig. 3d is flat from 3 layers up and lower at 1 layer. An independent calculation for h11B15N also finds the change saturated by three layers, with a larger monolayer factor (3.3 against about 1.7 here) [C-007]. Two layers are not plotted for Γ2,n.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with an independent cluster-expansion study for the few-layer range.

### C-08: simulation against measured reduction

**Check.** Reading Fig. 3d at 7×10^19 cm^-3 gives (2.0 µs)^-1 at 4 layers and about (0.8 µs)^-1 at 7, matching the quoted range. The measured (900 ns)^-1, and the 0.9–2 µs spread for Γ2,n^-1 from 220 to 194 ns, lie inside it. The density was chosen to match the thick flake, and the defect is placed mid-slab, which gives the largest rate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ranges overlap, as the text says, within a large uncertainty.

## Group C summary

- Verdicts: 6 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-05
- Registry changes made in this phase: C-09 added (the finite-volume explanation, separated from C-05)
