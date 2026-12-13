# Phase 3: Group C: Series-resistor analysis: film conductivities and interface conductance

Passages and figures re-read before this group: Sec. 2.3, p. 5; Fig. 3a; Sec. 2.3, p. 6; Fig. 3b; Conclusions p. 11 ('higher interfacial thermal conductance than c-SrTiO3'); Sec. 2.3, p. 6; ref. 16; Sec. 2.4, p. 6; Abstract ('lower than the bulk value due to boundary scattering'); Sec. 2.4, p. 6; Abstract; Fig. 3a, 3c; Sec. 2.4, p. 6; ref. 20; Sec. 2.4, p. 6–7; Conclusions p. 11; Fig. 3a, 3c; Sec. 2.4, p. 7; Fig. 3a; Sec. 2.4, p. 7; ref. 23; Sec. 2.4, p. 7; refs. 21, 22.

### C-01: Rising 1/Geff shows film contribution

**Check.** Fig. 3a: 1/Geff rises with nominal thickness for both phases. A film resistance d/κ is the ordinary reading; that interface terms might also change with thickness does not remove the film contribution, only its size (taken up in C-05).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: κ(c-SrTiO3) ≈ 2 W m−1 K−1

**Claim (verbatim).** "The thermal conductivity of the c-SrTiO3 films is about 2 W m−1 K−1." (Sec. 2.4, p. 6; Abstract; Fig. 3a, 3c)

**Internal evidence.** From Fig. 3a, 1/Geff ≈14.9, 16.5 and 18.0 m2 K GW−1 at 2, 4 and 8 nm; a least-squares line gives a slope of ≈0.5 m2 K GW−1 per nm, i.e. κ ≈1.9–2.0 W m−1 K−1, matching Fig. 3c. The three points lie close to the line. No uncertainty is given (P-21). Propagating the plotted ±2 MW m−2 K−1 on each Geff gives roughly ±0.4 W m−1 K−1 (this review's estimate), so '~2' is the appropriate precision.

**Literature.** No outside source is needed for the value; the bulk comparison is C-03.

**Alternatives.** Thickness-dependent interface terms or thickness errors would bias the slope; with three points spanning 6 nm the effect on an approximate value is modest.

**Standard practice.** Three thicknesses is a thin but usable series (P-32). An uncertainty should be quoted (P-21, P-22).

**Strongest reading.** The crystalline films have an effective conductivity of about 2 W m−1 K−1, uncertainty roughly ±20% by this review's estimate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3c

### C-03: Bulk SrTiO3 κ ≈ 11.5 W m−1 K−1 (ref. 20)

**Claim (verbatim).** "This value is much smaller than the bulk value of ~11.5 W m−1 K−1" (Sec. 2.4, p. 6; ref. 20)

**Internal evidence.** The comparison itself (2 versus about 11.5) is arithmetic; it rests on the cited value.

**Literature.** Ref. 20 is a Landauer calculation for bulk and thin-film silicon; its abstract deals only with Si [C-007]. Its full text could not be opened, so whether it mentions SrTiO3 is not settled, but nothing in the abstract suggests it reports a SrTiO3 bulk value.

**Alternatives.** The value may well be right; the cited source does not visibly support it.

**Standard practice.** A bulk SrTiO3 measurement should be cited (P-42).

**Strongest reading.** The bulk value is not shown to come from the cited source; any bulk value several times above 2 W m−1 K−1 leaves the comparison unchanged.

- **Verdict:** Unsupported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-007
- **Would settle it:** A citation to a measurement of bulk single-crystal SrTiO3 thermal conductivity at room temperature.

### C-04: Reduction explained by boundary scattering

**Claim (verbatim).** "can be explained by phonon boundary scattering" (Sec. 2.4, p. 6; Abstract ('lower than the bulk value due to boundary scattering'))

**Internal evidence.** No analysis is given. The series-resistor fit (Fig. 3a) assumes κ is the same at 2, 4 and 8 nm, whereas boundary scattering would make κ depend on thickness; the paper does not reconcile the two. No estimate of phonon mean free paths in SrTiO3 is offered.

**Literature.** Ref. 20 treats silicon [C-007]; it is not shown to bear on SrTiO3.

**Alternatives.** Point defects and oxygen vacancies or non-stoichiometry in MBE films grown at 380 °C and crystallized at 490 °C, grain boundaries, strain, or interlayer resistance absorbed into the slope could each lower κ; composition is not reported (P-26) and none is excluded.

**Standard practice.** A careful attribution would compare a mean-free-path estimate with the thickness, or show κ rising with thickness (P-9).

**Strongest reading.** The films conduct less than bulk; the cause is not identified.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4, Fig. 3a; C-007
- **Would settle it:** Film composition and defect characterization together with a mean-free-path estimate or a wider thickness series showing κ(d).

### C-05: κ(a-SrTiO3) ≈ 0.26 W m−1 K−1

**Claim (verbatim).** "the thermal conductivity of the a-SrTiO3 thin film is determined to be as low as ~0.26 W m−1 K−1" (Sec. 2.4, p. 6–7; Conclusions p. 11; Fig. 3a, 3c)

**Internal evidence.** Recomputed from Fig. 2d/3a: 1/Geff ≈14.3 (2 nm) and ≈21.8 (4 nm) m2 K GW−1, so κ = 2 nm / 7.55 m2 K GW−1 ≈0.265 W m−1 K−1 and 1/Gd=0 ≈6.8 m2 K GW−1 (Gd=0 ≈147 MW m−2 K−1); the paper's numbers follow. The line passes through exactly two points, one sample each, so the fit has no degrees of freedom and no test of linearity (C-09). No uncertainty is stated (P-21). This review's estimates: the plotted ±2 MW m−2 K−1 on Geff alone give ±0.04; a ±0.5 nm error in either thickness moves κ to 0.20–0.33; and if the interface resistance differed by 1, 2 or 3.75 m2 K GW−1 between the two samples, κ would be 0.31, 0.36 or 0.53. The excluded 8 nm point (A-02) lies far below the line.

**Literature.** Peng and Wilson obtained a-Si and a-Ge conductivities from series of 4–5 thicknesses each plus a wedge sample, so linearity and the intercept were tested [C-001].

**Alternatives.** (1) Different interface or interlayer resistance in the two separately grown samples (interlayer 1–2 nm, A-03), not excluded. (2) Thickness errors: nominal values, measurement method not stated (P-25), not excluded. (3) A 2 nm film that is discontinuous or intermixed (A-01), not excluded.

**Standard practice.** A thickness series normally has several thicknesses per phase, measured thicknesses, and an uncertainty on slope and intercept (P-32, P-22). Here these are absent; this is needed, not optional, because the value rests on one difference between two samples.

**Strongest reading.** If the 2 and 4 nm a-films have the stated thicknesses and identical interfaces, their resistance difference corresponds to about 0.26 W m−1 K−1; with plausible thickness or interface differences the value lies anywhere from about 0.2 to 0.5 W m−1 K−1.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, Fig. 3a; paper: Sec. 2.3, Sec. 4.1; C-001
- **Would settle it:** Measured thicknesses and interlayer thicknesses for each a-film plus at least two more fully amorphous thicknesses (or replicate films) with a fitted uncertainty.

### C-06: Gd=0 of a-SrTiO3 about twice c-SrTiO3

**Claim (verbatim).** "The Gd=0 of a-SrTiO3 (~150 MW m−2 K−1) is approximately twice as large as that of c-SrTiO3 (~70 MW m−2 K−1)." (Sec. 2.3, p. 6; Fig. 3b; Conclusions p. 11 ('higher interfacial thermal conductance than c-SrTiO3'))

**Internal evidence.** The intercepts recompute: c ≈14.1 m2 K GW−1 (≈71 MW m−2 K−1) from three points, a ≈6.8 (≈147) from two. But the directly measured Geff of the 2 nm films are the same within error (≈68 versus ≈70 MW m−2 K−1, Fig. 2c–d); the factor of two exists only after extrapolating the a-SrTiO3 line, which has the steeper slope, to zero thickness. The intercept and slope of a two-point line are fully anti-correlated: any error that raises κ(a) lowers Gd=0(a). With the interface-difference scenarios in C-05, Gd=0(a) would fall towards the c-SrTiO3 value. No uncertainty is given.

**Literature.** No outside source is needed for the fit; the comparison with ALD oxides is C-07.

**Alternatives.** A thickness-dependent interface term, or thickness error, would shift the a-SrTiO3 intercept (C-05); not excluded.

**Standard practice.** Intercepts from extrapolation need an uncertainty and more than two points (P-35, P-21).

**Strongest reading.** Under the series-resistor model with constant interfaces the a-SrTiO3 intercept is about twice the c-SrTiO3 one; the measured 2 nm conductances are equal, so a real difference in interface conductance is not demonstrated independently of C-05.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c–d; paper: Fig. 3a–b
- **Would settle it:** Additional a-SrTiO3 thicknesses or replicates giving an intercept with an uncertainty, or an independent interface measurement.

### C-07: Gd=0 comparable to ALD oxide stacks

**Claim (verbatim).** "comparable to the Gd=0 values reported for Al/oxide/Si structures with atomic-layer-deposited oxide layers…which are 144.5 (Al2O3), 110.7 (HfO2), and 124.8 (TiO2) MW m−2 K−1" (Sec. 2.3, p. 6; ref. 16)

**Internal evidence.** Comparison only; the paper's own intercepts are judged in C-06. 'Comparable' fits a-SrTiO3 (~150) better than c-SrTiO3 (~70).

**Literature.** The abstract of ref. 16 confirms TDTR of ALD Al2O3, HfO2 and TiO2 films on Si including boundary resistance [C-010]; the full text, which holds the specific values, could not be opened.

**Alternatives.** Not applicable.

**Standard practice.** P-42: different transducer (Al vs Pt) and deposition; the comparison is loose by nature.

**Strongest reading.** The numbers cannot be checked against the source from the material reached.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-010
- **Would settle it:** The values in ref. 16's results.

### C-08: Among the lowest reported for amorphous materials

**Claim (verbatim).** "which is among the lowest reported for typical amorphous materials including a-GeTe (0.20 W m−1 K−1) and a-Sb2Te3 (0.23 W m−1 K−1)" (Sec. 2.4, p. 7; refs. 21, 22)

**Internal evidence.** Both examples given are lower than 0.26, so they show that 0.26 is of the same order as known low-κ amorphous films, not that it is exceptional. No wider survey is given.

**Literature.** Ref. 21 plots amorphous GeTe at about 0.2 W m−1 K−1 (Fig. 2b) and states it agrees with the minimal-conductivity model [C-002]; ref. 22 reports 0.23 ± 0.023 W m−1 K−1 for amorphous Sb2Te3 [C-003]. Both values are cited correctly.

**Alternatives.** Not applicable.

**Standard practice.** A ranking claim would normally cite a compilation (P-42).

**Strongest reading.** The a-SrTiO3 value is comparable to the low values of amorphous GeTe and Sb2Te3, which are themselves slightly lower.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003
- **Would settle it:** A compilation of room-temperature κ for amorphous solids placing 0.26 W m−1 K−1 in context.

### C-09: Nearly linear thickness dependence of a-SrTiO3 resistance

**Claim (verbatim).** "This assumption is supported by the nearly linear thickness dependence of the thermal resistance of a-SrTiO3" (Sec. 2.4, p. 7; Fig. 3a)

**Internal evidence.** The a-SrTiO3 line in Fig. 3a is drawn through two points (2 and 4 nm), and two points always lie on a straight line, so they cannot show linearity. The only other film from the amorphous recipe (8 nm, ≈27.5 m2 K GW−1) lies far below the line (≈36.9 extrapolated); it is excluded as partially crystalline (A-02), which may be right but leaves no test.

**Literature.** Linearity was shown for a-Si and a-Ge with many thicknesses [C-001]; that is evidence by analogy, judged in C-10.

**Alternatives.** Not applicable: the issue is the absence of a test.

**Standard practice.** Testing linearity needs at least three fully amorphous thicknesses (P-32).

**Strongest reading.** Nothing in the a-SrTiO3 data tests linearity; the assumption rests on analogy with a-Si and a-Ge.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a, Sec. 2.4
- **Would settle it:** One or more additional fully amorphous thicknesses (e.g. 3 and 6 nm) on the same line.

### C-10: Linear behaviour in a-Si and a-Ge down to 3–4 nm (ref. 23)

**Check.** Ref. 23 reports little size effect 'from 4 nm to 90 nm for amorphous Ge and 3nm to 400nm for amorphous Si' with thermal resistance nearly linear in thickness [C-001]. Cited correctly; it is a different material, so it supports the assumption for a-SrTiO3 only by analogy.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-05, C-06, C-09
- Registry changes made in this phase: none
