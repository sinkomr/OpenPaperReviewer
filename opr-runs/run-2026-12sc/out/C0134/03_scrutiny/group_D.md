# Phase 3: Group D, Interpretation and comparisons

### D-01: Correlated calculations favour d8

**Check.** [17] gives weights 0.1, 0.55, 0.32 for d7, d8, d9 and a Wannier count of 8.24 [C-006]; [18] finds N = 8 the leading sector (0.47–0.52) [C-007]. "Dominant" means largest, with large fluctuations.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006; C-007
- **Summary:** Both sources find d8 the largest configuration.

### D-02: Ref. [11] equal occupation

**Claim (verbatim).** "whereas the equal-occupation model of Ref. [11] gives about 0.75 electron in each orbital." (p. 1; p. 5)

**Internal evidence.** None; the statement is imported.

**Literature.** [11] says that for d7.5, "if" dz2 is considered to roughly have the same occupation as dx2−y2, both have about 0.75 electrons [C-003]. It is an aside on hole doping in the conclusion, not a fitted or derived property of its two-orbital model.

**Alternatives.** Not applicable.

**Standard practice.** Attribute it as an assumption.

**Strongest reading.** Ref. [11] mentions that equal occupation would give about 0.75 electrons per orbital.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; paper: p. 5
- **Would settle it:** Quote the orbital fillings that the tight-binding model of [11] itself gives.
- **Summary:** Ref. [11] states equal occupation as a supposition, not a model result.

### D-03: Agreement with DMFT

**Claim (verbatim).** "Our result is consistent with the DMFT prediction of hz2 /hx2 −y2 ≃ 0.87 [17], which is obtained from Wannier occupations of 0.60 (dz2 ) and 0.54 (dx2 −y2 ) per spin orbital. Our accuracy does not distinguish this value from 1." (p. 3)

**Internal evidence.** (1 − 0.60)/(1 − 0.54) = 0.87 (recomputed). 0.94 ± 0.06 is 1.2σ from 0.87 and 1σ from 1.

**Literature.** [17] gives 0.54 (x²−y²) and 0.6 (3z²−r²) per spin-orbital at about 29.5 GPa [C-006]. The paper states the pressure mismatch on p. 4.

**Alternatives.** The reanalysis values without an added baseline (0.80–0.85) are also close to 0.87, so agreement with DMFT survives B-03 there; baseline variants are poorly constrained.

**Standard practice.** P-27.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006; paper: pp. 3–4
- **Summary:** (1−0.60)/(1−0.54) = 0.87, within error of the measurement; direction-dependent widths without a baseline stay close.

### D-04: d8 with ligand holes

**Claim (verbatim).** "Our result therefore suggests a Ni configuration close to d8 with the remaining holes residing on the oxygen ligands." (p. 3; p. 1)

**Internal evidence.** s-NIXS here gives only hz2/hx2−y2; p. 4 says the total h "is not measured". p. 5 says the equal-occupation picture at d7.5 gives a ratio of 1 "independently of h". So a ratio near 1 does not separate d8 from d7.5.

**Literature.** DMFT and EELS favour charge transfer [C-006, C-008]; that is independent support for d8 character, not something this ratio adds.

**Alternatives.** Itinerant equal filling at any h; mixtures of d7 (dz2 and x²−y² occupied variously), d8 and d9.

**Standard practice.** An absolute hole count against a reference compound, which the paper says it lacks (P-27).

**Strongest reading.** The ratio is compatible with a Hund's-coupled d8 picture, among others.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 3–5
- **Would settle it:** Absolute Ni M1 intensity against a Ni2+ reference (e.g. NiO) normalised to a common standard.
- **Summary:** A ratio of hole numbers does not fix their total; the paper's own d7.5 case also gives 1.

### D-05: Hund coupling governs occupations

**Claim (verbatim).** "In this picture, Hund’s coupling rather than the bonding–antibonding splitting of dz2 governs the eg occupations." (p. 3)

**Internal evidence.** The sentence opens "In this picture", so it is an interpretation resting on D-04. No Hund-sensitive quantity (spin state, multiplet splitting) is measured.

**Literature.** [25] discusses Hund coupling and d8 ligand-hole character from RIXS [C-010]; that is its own evidence.

**Alternatives.** Self-doping and hybridisation that fill dz2 and x²−y² holes comparably; an equal-filling itinerant band structure.

**Standard practice.** A local-moment or multiplet probe.

**Strongest reading.** A Hund-coupled d8 picture would explain the ratio.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** Calculations showing that the measured ratio requires J_H, e.g. DMFT with J_H varied for this compound.
- **Summary:** Nothing measured separates Hund coupling from other routes to comparable hole numbers.

### D-06: Close to the Hund value

**Claim (verbatim).** "close to value expected in a Hund’s-coupling picture." (abstract)

**Internal evidence.** 0.94 ± 0.06 is 1σ from 1.

**Literature.** High-spin d8 gives one hole per eg orbital: ratio 1 (recomputed).

**Alternatives.** Line shape (B-03). Closeness to 1 also follows without Hund coupling (D-04).

**Standard practice.** P-24.

**Strongest reading.** Under a common line shape the ratio is within about one standard error of 1.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: abstract, p. 3; C-002
- **Would settle it:** As C-04.
- **Summary:** Holds for the common-shape analysis; direction-dependent widths give about 0.8, midway between 2/3 and 1, or less.

### D-07: Reference ratios

**Check.** Low-spin d7 (dz2 occupied by one): holes 1 and 2, ratio 0.5. Filled bonding band at d7.5: 1 and 1.5, ratio 2/3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 3
- **Summary:** Counting gives 1/2 and 2/3.

### D-08: Ligand holes of in-plane symmetry

**Claim (verbatim).** "These extra Ni 3d electrons are transferred from the neighboring oxygen, leading to ligand holes with mainly in-plane x2 − y 2 symmetry, which is reminiscent of Zhang–Rice singlet states in cuprates [3]." (p. 3)

**Internal evidence.** 1.08 − 0.5 = 0.58 and 1.2 − 1.0 = 0.2 (recomputed). The sum, 0.78, against 8.24 − 7.5 = 0.74 implies a t2g count of 5.96.

**Literature.** [17] gives the occupations [C-006]; this review did not find there a statement on ligand-hole symmetry. EELS [22] finds holes on both planar and inner apical O [C-008].

**Alternatives.** Transfer also involves La 5d states; Wannier occupations in a d-only basis partly include O 2p weight.

**Standard practice.** Projected O 2p occupations.

**Strongest reading.** Relative to ionic d7.5, the DMFT adds more electrons to x²−y² than to dz2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-006; C-008
- **Would settle it:** O 2p orbital-resolved hole counts from the calculation.
- **Summary:** Follows roughly from [17] counts, but is not a ligand-hole calculation or a measurement.

### D-09: DFT+U charge on Ni

**Claim (verbatim).** "DFT+U calculations of La3 Ni2 O7 likewise find a Ni 3d charge close to d8 on all Ni sites, the d7 character of the low-spin sites appearing only in the spin density [16]." (p. 3)

**Internal evidence.** Imported statement.

**Literature.** arXiv:2407.14409v1 of [16] predicts a "spin-charge stripe" with alternating formally d7 and d8 sites [C-009]; no statement that all sites have a 3d charge close to d8 was found in it. The published title differs, so the published text may have changed; it was not open. This is the preprint's version only.

**Alternatives.** Formal valence and integrated 3d charge can differ; the published paper may make that point.

**Standard practice.** Not applicable.

**Strongest reading.** Not judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-009
- **Would settle it:** Check the published Phys. Rev. Materials text for the site-resolved 3d charges.
- **Summary:** The preprint read reports a charge-spin stripe with formal Ni2+ and Ni3+; the published text was not accessible.

### D-10: Vacancies do not bias the ratio

**Claim (verbatim).** "A slight oxygen deficiency is therefore not expected to bias the ratio in a definite direction." (p. 4)

**Internal evidence.** The oxygen content of this crystal is not reported.

**Literature.** The preprint of [22] finds vacancies mainly on inner apical sites and pre-edge weight on inner apical and planar O [C-008]; no quantitative "almost equally" was found. The published version was not open.

**Alternatives.** Vacancies on the inner apical site act directly on dz2, so a bias toward one orbital is conceivable.

**Standard practice.** Report δ for the crystal.

**Strongest reading.** Not judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-008
- **Would settle it:** Oxygen content of the measured crystal and the orbital-resolved effect of δ.
- **Summary:** The premise that vacancies fill planar and apical ligand holes about equally was not found in the accessible version of [22].

### D-11: Electron-occupation ratio

**Claim (verbatim).** "our hole ratio of 0.94 yields an electron-occupation ratio nx2 −y2 /nz2 ≃ 0.90–0.95, and no lower than 0.73 for the lowest hole ratio found when the width of the Ni peak is varied (0.83, for 7 eV)." (pp. 4–5)

**Internal evidence.** Recomputed: h = 2.5 gives 0.90, h = 1.72 gives 0.95; r = 0.83 at h = 2.5 gives 0.73. At h = 2.5, r = 0.80 gives 0.69 and r = 0.67 (a baseline variant) gives 0.50.

**Literature.** h = 1.72 from [17] [C-006].

**Alternatives.** B-03.

**Standard practice.** P-4.

**Strongest reading.** 0.90–0.95 under a common line shape; no firm lower bound.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 4–5
- **Would settle it:** As C-04.
- **Summary:** Arithmetic is right; the lower bound covers only common-width variants.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
