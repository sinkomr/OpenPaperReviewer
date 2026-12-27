# Group C: Thermodynamics and heavy electrons

### C-01: γ of the parent

**Check.** Fig. 2h gives γ = 0.113 J mol⁻¹ K⁻² for x = 0. Naren et al. [C-001] report 108.41 mJ mol⁻¹ K⁻² with the same three-term fit, and Nie et al. [C-009] report 117.1; 113 lies between them. The fit range is in the unavailable SI, but the parent has no magnetic transition in the fit window, so the value is routine.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2h; C-001; C-009
- **Summary:** γ = 113 mJ mol⁻¹ K⁻² agrees with 108 and 117 mJ mol⁻¹ K⁻² from two other groups' measurements.

### C-02: γ = 200 at x = 0.27 "comparable to f-electron heavy fermions"

**Claim (verbatim).** "For x = 0.27, a moderately high γ of 200 mJ mol−1 K−2 is obtained. This value is remarkably large among d-electron based materials and comparable to that of f-electron heavy-fermion materials" (p. 8)

**Internal evidence.** Fig. 2h: 0.201 J mol⁻¹ K⁻². Per transition-metal atom this is 200/17 ≈ 12 mJ mol⁻¹ K⁻² (calculation). Prototypical f-electron heavy fermions are quoted per mole of f ions, with γ of hundreds to thousands mJ mol⁻¹ K⁻² per f ion (for example CeCu6 ≈ 1600, quoted in [C-003]). The comparison here is between a value per 32-atom formula unit and values per single heavy ion. The same issues of magnetic contribution apply as in C-04 (Tf = 2.7 K for this sample, at the bottom of the 2 K fit window).

**Literature.** [C-003] lists CeCu6 at 1600 mJ mol⁻¹ K⁻² and Cu at 0.695.

**Alternatives.** The large per-formula-unit value comes in part from the 17 transition-metal atoms per formula unit, not from a heavy mass per electron.

**Standard practice.** Comparisons of mass enhancement use γ per mole of the relevant ion, or the ratio γ/γband (P-26).

**Strongest reading.** γ per formula unit is large; per transition-metal atom it is ≈ 12 mJ mol⁻¹ K⁻², not comparable to f-electron heavy fermions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2h; C-003
- **Would settle it:** γ quoted per transition-metal atom and as γ/γband for each x.
- **Summary:** The comparison with f-electron heavy fermions uses γ per 32-atom formula unit; per transition-metal atom γ is ≈ 12 mJ mol⁻¹ K⁻².

### C-03: Fe doping enhances γ and m* (headline)

**Claim (verbatim).** "Fe doping results in a further enhancement of both the γ and electron effective masses." (Abstract)

**Internal evidence.** Fig. 2h: γ rises from 0.113–0.121 (x = 0, 0.10) to 0.20–0.22 (x = 0.27–0.48) and 0.312 (x = 0.67). m* rises from 28 to 45 m0, but almost entirely at x = 0.48 and 0.67; for x = 0.10–0.34, m* stays at 28.5–30 m0 because the single-band ne jumps fivefold (B-04). The rise of γ coincides with the appearance of spin freezing: Tf = 2.7, 2.9, 3.2, 7.0 K for x = 0.27, 0.34, 0.48, 0.67 (Fig. 3a), and the largest γ belongs to the sample with the highest Tf. The γ values are fit parameters of Eq. (1), which has no magnetic term, over a range that starts at 2 K and is otherwise stated only in the SI. Recomputing m* = 3ħ²γ/(kB²kF Vm) with kF = (3π²ne)^(1/3), a = 9.909 Å, Z = 2 (calculation): x = 0.34 → 33.6 m0, x = 0.48 → 34.5 m0; the ratio m*(0.48)/m*(0.34) should be 1.03 from the plotted γ and ne, but Fig. 2h shows 37.5/30 = 1.25. The m* method is single-band and inherits B-04.

**Literature.** Okamoto et al. [C-002], the paper's own ref. 8, find in a spin-glass d-electron system that C/T has a broad maximum that moves with the spin-glass temperature: "both the two peaks in C / T and ZFC χ appear at 4 K for x = 3.46".

**Alternatives.** (i) Magnetic heat capacity of the Fe moments, released near and above Tf, inflating the fitted γT term: see the entropy estimate in C-04. (ii) Single-band m* and ne artefacts (B-04). The paper tests neither: no C(T) in field, no fit-range variation, no C/T vs T² plot, no magnetic entropy.

**Standard practice.** Where moments freeze in or near the fit window, γ is checked in a magnetic field, by varying the fit range, and by an entropy balance (P-24, P-11). m* from γ and ne in a multiband metal is quoted as model-dependent (P-25).

**Strongest reading.** The low-temperature C/T fitted with Eq. (1) increases with Fe content. Whether the increase is electronic is not established, and the m* trend inherits the single-band analysis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Fig. 2g, 2h, 3a; C-002
- **Would settle it:** C(T) for x = 0.48 and 0.67 to below 0.5 K in fields of several tesla, with the magnetic entropy compared with the excess over the parent.
- **Summary:** The fitted C/T rises with Fe, but its rise tracks Tf and the fit has no magnetic term; the m* trend rests on a single-band ne.

### C-04: γ = 312 mJ mol⁻¹ K⁻², m* = 45 m0 at x = 0.67 (headline)

**Claim (verbatim).** "At x = 0.67, m* is enhanced to 45 m0 and γ reaches a maximum value of 312 mJ mol-1 K-2, nearly three times larger than that of the parent compound." (p. 8)

**Internal evidence.** Fig. 2h shows 0.312 and 45 m0; 312/113 = 2.76, "nearly three times" is right. For x = 0.67 the spin-freezing peak is at Tf = 7.0 K (Fig. 3a, 3b), inside the 2–15 K range of Fig. 2g. The excess over the x = 0.10 value is ≈ 0.19 J mol⁻¹ K⁻². Order-of-magnitude estimate of the magnetic entropy of 0.67 Fe per formula unit (calculation): Smag = xR ln(2S + 1) = 0.67 × 8.314 × ln 2 = 3.86 J mol⁻¹ K⁻¹ for S = ½, 6.1 for S = 1, 9.0 for S = 2. A contribution Cmag ≈ γmag T spread over 0–15 K carries entropy γmag × 15 K, so the S = ½ entropy alone corresponds to γmag ≈ 0.26 J mol⁻¹ K⁻², and larger spins give more. That is the same size as the excess γ. Assumptions: all Fe carry moments (Fig. 3c gives ≈ 0.6 µB per Fe at 2 K and 17 kOe, unsaturated, from M ≈ 1.0 emu/g and a molar mass of 2199 g/mol), and a sizeable fraction of the entropy is released below 15 K. If only a third of it is released in the window, the magnetic term is still about half the excess. The conclusion that magnetic entropy can account for much of the excess is insensitive to S and robust to a factor of 3 in the released fraction. The m* = 45 m0 recomputes to ≈ 49 m0 with ne = 2.5 × 10²⁷ m⁻³ (agreement within the unknown lattice constant and ne used), and inherits B-04.

**Literature.** [C-002] reports a C/T maximum tied to spin-glass freezing in a d-electron system.

**Alternatives.** Magnetic (spin-glass) heat capacity; a Schottky contribution of Fe moments in the internal field; multiband m* (B-04). Nothing in the paper excludes the first two.

**Standard practice.** As in C-03 (P-24, P-11, P-3). No uncertainty is given on γ or m*.

**Strongest reading.** A three-term fit of C(T) between about 2 and 15 K gives a linear coefficient of 0.31 J mol⁻¹ K⁻² for x = 0.67. That this is an electronic Sommerfeld coefficient, and that m* = 45 m0, is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Fig. 2g, 2h, 3a, 3b, 3c; C-002
- **Would settle it:** C/T of x = 0.67 to 0.4 K in 0, 3 and 9 T, with the entropy integrated from 0.4 to 30 K and compared with xR ln(2S + 1).
- **Summary:** The 312 mJ mol⁻¹ K⁻² is a fit parameter over a window containing Tf = 7 K; the Fe magnetic entropy is large enough to supply the excess.

### C-05: Second only to LiV2O4 (headline)

**Claim (verbatim).** "At a doping level of x = 0.67 in Rh17-xFexS15, γ reaches 312 mJ mol-1K-2, second only to the well-documented d-electron heavy-fermion material LiV2O4." (Abstract)

**Internal evidence.** The comparison is per mole of formula unit: Rh16.33Fe0.67S15 has 17 transition-metal atoms and 32 atoms per formula unit; LiV2O4 has 2 V and 7 atoms. Per mole of transition metal (calculation): LiV2O4 420/2 = 210; YMn2Zn20 (In-doped) 280/2 = 140; Cs(Fe,Cr)2As2 270/2 = 135; Rh16.33Fe0.67S15 312/17 = 18 mJ mol⁻¹ K⁻²; the parent 113/17 = 6.6. On that basis the material is an order of magnitude below the others it is ranked with. A ranking per formula unit grows with the size of the formula unit: doubling the formula unit doubles γ.

**Literature.** Kondo, Johnston & Miller [C-004] give γ(1 K) ≈ 0.42 J mol⁻¹ K⁻² per mole of LiV2O4 formula units and call it "the largest value reported for any metallic d-electron compound". Okamoto et al. [C-002] (ref. 8) report "a large value of 280 mJ K−2 mol−1" for In-doped YMn2Zn20, and Crispino et al. [C-003] (ref. 64) report 270 mJ/mol K² for Cr-doped CsFe2As2 and name YMn2Zn20 and Ca1.5Sr0.5RuO4 as "the only others with γ >200 mJ/mol K2". Per formula unit, therefore, 312 would indeed rank between 420 and 280, as stated. The paper cites the runners-up but does not state that the ranking is per formula unit.

**Alternatives.** The ranking is an artefact of normalization; and the 312 may include magnetic heat capacity (C-04).

**Standard practice.** Comparisons of heavy-fermion character use γ per mole of the correlated ion, or γ/γband, or the Kadowaki–Woods and Wilson ratios (P-26, P-15).

**Strongest reading.** Per mole of formula unit, the fitted coefficient 312 mJ mol⁻¹ K⁻² is larger than the published values of other d-electron systems except LiV2O4. As a measure of electron mass enhancement, which is what "heavy-fermion" ranking implies, it is not second to LiV2O4: per transition-metal atom it is ≈ 18 against 210.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: p. 8, Fig. 2h; C-002; C-003; C-004
- **Would settle it:** γ per mole of transition-metal atom and γ/γband for the compounds compared, with the electronic γ of x = 0.67 established as in C-04.
- **Summary:** The ranking holds only per 32-atom formula unit; per transition-metal atom γ is ≈ 18 vs 210 mJ mol⁻¹ K⁻² for LiV2O4.

### C-06: Debye temperature trend

**Check.** Recomputed (calculation): ΘD = 472 K with r = 32 gives β = 12π⁴Rr/(5ΘD³) = 0.59 mJ mol⁻¹ K⁻⁴, close to Naren's β = 0.657 [C-001]. Fig. 2i values (4.72 → 4.20 × 10² K) match the text. The "abrupt" drop at x = 0.48–0.67 coincides with the higher Tf, so β may also absorb magnetic heat capacity (C-04), but the claim is only that the fitted ΘD changes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2i; C-001
- **Summary:** Fitted ΘD values match the text and recompute consistently from β.

### C-07: λe-p mirrors Tc

**Check.** Recomputed from Eq. (3) (calculation): x = 0, ΘD = 472 K, Tc = 5.3 K, µ* = 0.13 → λ = 0.574; x = 0.48, ΘD = 445 K, Tc = 1.85 K → λ = 0.466; matching Fig. 2i. Because λ is computed from Tc and ΘD alone, and ΘD is nearly constant, the "mirroring" holds by construction and carries no independent information.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The λe-p values recompute from Eq. (3); the mirroring of Tc is built into McMillan's formula.

### C-08: Samples "x ≤ 0.67" fall in the unconventional regime

**Claim (verbatim).** "Notably, it is found that Rh17-xFexS15 samples with x ≤ 0.67 fall well within the unconventional superconductivity regime" (p. 8)

**Internal evidence.** Fig. 2j has five stars, not six, and x = 0.67 is not superconducting down to 0.4 K (p. 6), so it cannot appear on a Tc–TF plot; the text should read x ≤ 0.48. TF recomputed from Eq. (4) with the plotted m* (calculation): x = 0: 82 K; x = 0.27–0.34: ≈ 267 K; x = 0.48: 208 K, consistent with the stars at ≈ 100–360 K within reading. The positions inherit the single-band ne and m* (B-04).

**Literature.** Uemura et al. (ref. 49) [C-012], record only.

**Alternatives.** With a multiband ne (B-04), TF moves by the factor ne^(2/3)/m*, which could be several.

**Standard practice.** The Uemura classification uses TF derived from the superfluid density ns/m* (muon spin rotation or penetration depth) (P-25).

**Strongest reading.** Using single-band ne and m*, the five superconducting samples (x ≤ 0.48) plot inside the band drawn for unconventional superconductors.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-04
- **Basis:** paper: Fig. 2j, p. 6, p. 8
- **Would settle it:** TF from a measured superfluid density (λ(0)), and correcting the text to the superconducting samples.
- **Summary:** Only x ≤ 0.48 are superconducting and plotted; their positions rest on single-band ne and m*.

### C-09: Uemura position suggests unconventional SC

**Claim (verbatim).** "suggesting that the superconductivity in this system may be unconventional." (p. 9)

**Internal evidence.** The position depends on TF = ħ²(3π²ne)^(2/3)/(2kBm*) from Hall and γ (B-04, C-04). For the parent, Tc/TF ≈ 5.3/82 ≈ 0.06; with ne and m* uncertain by factors of a few, TF is uncertain by a comparable factor, and the boundary between the bands is a factor of 10 wide.

**Literature.** Kim et al. [C-006] report a nodal gap in the parent from penetration depth, which is direct evidence bearing on unconventional pairing in x = 0, but it is not used here, and the paper's ref. 45 [C-009] title asks "Nodal or nodeless?", a point under debate.

**Alternatives.** Low TF from an underestimated ne in a compensated metal places a conventional superconductor in the "unconventional" band.

**Standard practice.** Unconventional pairing is argued from gap structure (penetration depth, thermal conductivity, phase-sensitive tests), not from Uemura position alone (P-12).

**Strongest reading.** The Uemura placement is compatible with, but does not test, unconventional pairing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-08
- **Basis:** paper: Fig. 2j, Eq. (4); C-006
- **Would settle it:** superfluid density from µSR or λ(T) for x = 0.27–0.48, and gap-structure measurements in the doped samples.
- **Summary:** Uemura position from a single-band TF does not test the pairing mechanism.

## Group C summary

- Verdicts: 3 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04, C-05 (F-03); C-09 (F-02)
- Registry changes made in this phase: none
