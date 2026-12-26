# Group C: XPS measurements and band offsets

### C-01: reference core levels

**Check.** Labels in Fig. 2a, b agree with the text; fitted spin-orbit splittings are consistent across all panels.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 2b
- **Summary:** Values match the fitted panels; splittings 0.60 and 0.58 eV.

### C-02: reference VBM values

**Claim (verbatim).** "The extracted VBM values are 0.67 eV for pristine Si-NM and 0.32 eV for pristine Ge." (p. 7)

**Internal evidence.** Fig. 2d is labelled 0.30 eV. With 0.30: (99.46-0.67)-(29.27-0.30) = 69.82 eV, giving 70.03-69.82 = 0.21 and 69.90-69.82 = 0.08 eV as reported. With 0.32 one gets 0.19 and 0.06. Table 1 also swaps the rows: "Pristine Ge" holds the Si values and "Pristine Si-NM" the Ge values.

**Literature.** None needed.

**Alternatives.** Typographical error.

**Standard practice.** Text, figure and table must agree (P-8).

**Strongest reading.** Si 0.67 eV and Ge 0.30 eV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d, Table 1
- **Would settle it:** Correct the text.
- **Summary:** Fig. 2d and Table 1 give 0.30 eV for Ge, and only 0.30 reproduces the offsets.

### C-03: interface core levels

**Check.** Fig. 3 labels, text and Table 1 agree for both samples. Uncertainties are not given (treated under C-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Text, panels and Table 1 agree for all four values.

### C-04: profiling approaches the interface

**Check.** Figs. S5d and S6d show Ge rising and Si falling late in each profile.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. S5d, S6d
- **Summary:** The intensity trends are plain.

### C-05: crystallinity intact after milling

**Claim (verbatim).** "The stable peak position and consistent line shape of the Si 2p (Fig. S5, SI) feature throughout the etching sequence confirm that the single-crystalline quality of the Si NM remained intact" (p. 8)

**Internal evidence.** The overlaid spectra of Fig. S5c are not shown normalized or with widths, so even constancy of shape is hard to read. XPS core levels of amorphous and crystalline Si differ only slightly (recollection), and 500 eV Ar+ is used for most of the profile.

**Literature.** None relied on.

**Alternatives.** A thin amorphized, mixed layer at the surface would give a similarly stable spectrum, because the surface is renewed at every step.

**Standard practice.** Damage must be bounded to use sputtered interfaces for offsets (P-13).

**Strongest reading.** No gross chemical change of Si 2p is seen during profiling.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S5, p. 8
- **Would settle it:** Post-profiling Raman, RHEED/XPD or cross-section TEM; offsets versus Ar+ energy and residual Si thickness.
- **Summary:** Core-level position and shape do not measure crystalline order.

### C-06: remaining Si below 10 nm

**Check.** Calculation (assumption: inelastic mean free path of Ge 3d photoelectrons in Si about 3 nm, comparable sensitivity factors): equal intensities give t ≈ 3 nm x ln 2 ≈ 2 nm, within the stated bound.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 8, Figs. S5d, S6d
- **Summary:** A detectable Ge 3d comparable to Si 2p implies a few nm of Si.

### C-07: Kraut equation as printed

**Claim (verbatim).** "Valence-band offsets for both heterostructures were calculated using the Kraut method:26 … where ECL and EVBM represent the core levels of materials and the valence-band maximum" (p. 9, equation)

**Internal evidence.** Printed: (ECL-EVBM)Si - (ECL-EVBM)Ge + ΔCL = 69.82 + 70.03 = 139.85 eV for the grafted sample. The reported 0.21 eV is ΔCL - [(ECL-EVBM)Si - (ECL-EVBM)Ge] = 70.03 - 69.82.

**Literature.** Ref. 26 [C-002] is the source of the method; only the abstract was read.

**Alternatives.** Typographical sign error.

**Standard practice.** P-8.

**Strongest reading.** The tabulated offsets follow from the correct Kraut combination.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9 equation, Table 1
- **Would settle it:** Print the equation as evaluated.
- **Summary:** As printed the sign pattern gives about 140 eV; the numbers use a reversed Ge-Si reference term.

### C-08: bonded VBO 0.08 eV

**Claim (verbatim).** "The Si/Ge heterostructure exhibits a valence band offset (VBO or ∆EV) value of 0.08 eV." (p. 10, Table 1; abstract)

**Internal evidence.** The arithmetic follows from Figs. 2 and 3 (see C-02). The paper gives no uncertainty and no replicate. Ge reference: 29.27 - 0.30 = 28.97 eV.

**Literature.** Kraut et al. [C-002] give Ge 3d to VBM = 29.55 ± 0.02 eV on Ge(110). Estimate (assumption: this is the doublet centroid; splitting 0.58 eV, weights 3:2) Ge 3d5/2 - VBM ≈ 29.55 - 0.23 = 29.32 eV. Using it would raise the VBO by about 0.35 eV, to about 0.43 eV. The conversion does not hinge on how the unresolved doublet was read: a weighted centroid (0.23 eV above 3d5/2) and the midpoint at half height of a 3:2 pair (0.22-0.23 eV for widths of 0.7-1.2 eV) agree; if 29.55 eV were already a 3d5/2 value the gap would be larger (0.58 eV). Published XPS offsets for strained Si on Ge(100) are 0.22 ± 0.13 [C-003] and 0.17 ± 0.13 eV [C-004], which the paper's 0.08 and 0.21 eV agree with; Ge on Si(100) gives 0.74-0.83 eV, and the strain-averaged offset is 0.49 ± 0.13 eV [C-003]. The paper states no strain for its Si membrane, so this literature does not by itself contradict either value. Component-resolved values [C-005] were not retrieved.

**Alternatives.** (a) Linear extrapolation of the Ge VB edge placing the VBM too deep; (b) Fermi-level or band-bending differences between references and interfaces; (c) sputter damage; (d) a real interface dipole. Only (d) is the paper's reading; none of the others is excluded.

**Standard practice.** Offsets are normally quoted with an uncertainty near 0.1 eV and compared with published values (P-2, P-7).

**Strongest reading (the narrower statement established).** The Ge valence-band edge lies above the Si edge by a modest amount; 0.08 eV is the value for this paper's references, and the magnitude is not fixed to better than a few tenths of an eV (about 0.08 to 0.43 eV across the two Ge references).

**Defence.** The authors can point to Figs. 2 and 3 and Table 1: the arithmetic is reproducible and both references were treated alike, and Si-on-Ge literature values are close. This keeps a positive, modest offset but not the quoted figure without an uncertainty.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1, Fig. 2d; C-002; C-003; C-004
- **Would settle it:** Remeasure (Ge 3d5/2 - VBM) with a model-DOS fit on the same Ge, repeat on several samples, and give a propagated uncertainty.
- **Summary:** A modest positive offset stands; 0.08 eV itself has no uncertainty and could be near 0.43 eV with a published Ge reference.

### C-09: grafted VBO 0.21 eV

**Claim (verbatim).** "The Si/Al2O3/Ge heterostructure exhibits a larger VBO of 0.21 eV." (p. 10, Table 1; abstract)

**Internal evidence.** Same inputs as C-08 apart from the interface separation 70.03 eV. No uncertainty.

**Literature.** The same reference estimate [C-002] would give about 0.56 eV. Ge/Si with an interlayer is not the system of [C-003], so that comparison is indicative only; the reported 0.21 eV agrees with the Si-on-Ge value there (0.22 ± 0.13 eV).

**Alternatives.** As in C-08, plus fixed charge in Al2O3 and carbon (B-05).

**Standard practice.** P-2, P-7, P-9.

**Strongest reading (the narrower statement established).** The Ge valence-band edge lies above the Si edge by some tenths of an eV (about 0.21 to 0.56 eV across the two Ge references), and under identical referencing 0.13 eV above the bonded sample's value.

**Defence.** Table 1 and Figs. 2, 3 make the number reproducible; they do not fix the Ge reference or give an uncertainty, so the offset needs evidence it lacks but is not overturned.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1, Fig. 2d; C-002; C-003
- **Would settle it:** As for C-08; for the oxide-interlayer case also check the potential drop across the Al2O3.
- **Summary:** A positive offset of some tenths of an eV stands; 0.21 eV itself rests on an unchecked Ge reference, without uncertainty or replicate.

### C-10: type-I alignment for both

**Claim (verbatim).** "Interface-sensitive X-ray photoelectron spectroscopy combined with Kraut analysis reveals type-I band alignment for both structures" (Abstract; p. 10, Fig. 4)

**Internal evidence.** With gaps 1.12 and 0.66 eV, CBO = 0.46 - VBO, so type I requires 0 < VBO < 0.46 eV. No uncertainty is given.

**Literature.** With the reference estimate under C-08, VBO ≈ 0.43 and 0.56 eV and CBO ≈ +0.03 and -0.10 eV: marginal for the bonded and staggered for the grafted sample.

**Alternatives.** Type II or nearly flat conduction band.

**Standard practice.** A lineup type should be stable against the stated uncertainty (P-2).

**Strongest reading.** Type I follows from the tabulated numbers only if the references are right to better than a few tenths of an eV.

**Defence.** Strongest reply: Table 1 gives CBO +0.24 and +0.38 eV, well away from zero, by a standard method. Those margins (0.21 and 0.08 eV to the nearer type boundary) are no larger than the unquantified reference uncertainty, and the paper states none. Unlike the offsets, a lineup type has no weaker form that still says type I for both, so the severity stays Critical. It rests on the missing uncertainty (paper) and on [C-002] (abstract), not on a shown error.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-08, C-09
- **Basis:** paper: Table 1, p. 10; C-002
- **Would settle it:** Offsets with uncertainty that stay within 0 to 0.46 eV.
- **Summary:** Type I needs VBO below 0.46 eV; a plausible reference error moves the grafted case past it.

### C-11: VBO increases with grafting

**Claim (verbatim).** "the valence-band offset increases from ~0.08 eV for directly bonded Si/Ge to ~0.21 eV for grafted Si/Al2O3/Ge" (Abstract; p. 12-13)

**Internal evidence.** The difference is independent of the reference values: (99.51-29.48) - (99.54-29.64) = 0.13 eV. The paper says they were analysed "at two different times but under identical conditions" (p. 8), yet after different sputter durations (about 570 s and 360 s, Figs. S5, S6). No fit or repeat uncertainty is given; the Ge 3d doublet is unresolved.

**Literature.** No source needed.

**Alternatives.** Sputter depth and damage, charging or band bending, session-to-session drift, carbon on one sample only, different anneals.

**Standard practice.** A difference of this size needs an uncertainty and repeats (P-2, P-9).

**Strongest reading.** In one sample of each type the Si 2p - Ge 3d separation differed by 0.13 eV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1, p. 8, Figs. S5, S6
- **Would settle it:** Several independently made samples of each type measured in alternation, with sputter depth matched.
- **Summary:** One sample each, different sessions, no uncertainty: a 0.13 eV difference of core-level separations.

### C-12: conduction-band offset reduction

**Claim (verbatim).** "The corresponding CBO changes from ~0.38 eV to ~0.25 eV, demonstrating a substantial redistribution of the electron and hole barriers" (p. 12; abstract)

**Internal evidence.** 1.12 - 0.66 - 0.21 = 0.25 eV (Table 1 and Fig. 4 say 0.24); 1.12 - 0.66 - 0.08 = 0.38 eV. No independent conduction-band measurement; assumed bulk gaps.

**Literature.** See C-08.

**Alternatives.** Same as C-08.

**Standard practice.** Derived quantities carry the inputs' uncertainty (P-2).

**Strongest reading (the narrower statement established).** Given equal gaps, the CBO of these two samples differs by 0.13 eV, opposite in sign to the VBO difference (one sample each, as in C-11). The absolute values 0.38 and 0.25 eV and a "substantial redistribution" are not established.

**Defence.** Table 1 and Fig. 4 give the arithmetic; the difference survives any common reference error, the absolute barriers do not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-08, C-09
- **Basis:** paper: Table 1, Fig. 4
- **Would settle it:** As for C-08.
- **Summary:** The 0.13 eV difference mirrors the VBO difference; absolute conduction offsets inherit the reference uncertainty, and 0.24 and 0.25 both appear.

### C-13: core levels shift to higher binding energy

**Claim (verbatim).** "The Si and Ge core-level peak positions at the Si/Ge interface shift to higher binding energies than those at the Si/Al2O3/Ge interface." (p. 9, Fig. 3)

**Internal evidence.** Si: 99.54 - 99.51 = 0.03 eV, near the 0.02 eV step. Ge: 29.64 - 29.48 = 0.16 eV. Absolute positions depend on band bending and charge.

**Literature.** None needed.

**Alternatives.** Referencing drift between sessions.

**Standard practice.** P-3.

**Strongest reading.** The Ge 3d peak sits higher in the bonded sample.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Repeatability of binding energies across sessions and samples.
- **Summary:** Ge differs by 0.16 eV; Si by 0.03 eV, which is not shown to be significant.

## Group C summary

- Verdicts: 4 Supported, 5 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-08, C-09, C-11, C-13
- Registry changes made in this phase: none
