# Phase 3: Group A, Structure and diffraction

### A-01: XRD single phase

**Check.** The XRD pattern is not shown anywhere and there is no supplement. The 20 K neutron fit (Fig. 1a) shows no large unindexed peaks, which supports the absence of a major impurity phase. No impurity detection limit is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 3
- **Would settle it:** Show the XRD pattern with its refinement and state an impurity limit.
- **Summary:** XRD pattern is not shown; the neutron Rietveld fit is the only visible phase evidence.

### A-02: Lattice parameters

**Check.** Units (presumably Å) and temperature are missing from the printed values (XRD, stated as room temperature). They differ from Li et al.'s 5.58865(6) and 21.9115(4) Å [C-005] by less than 0.1 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 3; C-005
- **Summary:** Values are within 0.1 % of the independently reported single-crystal values.

### A-03: Average hexagonal structure with one Pr site describes the data

**Claim (verbatim).** "Neutron diffraction is consistent with a hexagonal average structure described by a single crystallographic Pr(2d) site" (Abstract, p. 1)

**Internal evidence.** Fig. 1a and Table I: Rp 5.67 %, Rwp 6.51 %, RB 2.13 %. The site multiplicities give Mg 0.98 and Al 11.02 per formula unit and O 19, consistent with the formula (my sum over Table I).

**Literature.** Li et al. refined single crystals with one Pr 2d site [C-005]; Cao and Kumar find a small split fraction [C-002, C-003].

**Alternatives.** A small split fraction can hide inside a good single-site fit; that is judged in A-04 to A-06.

**Standard practice.** No chi-squared or displacement parameters are given (P-16); optional for this wording.

**Strongest reading.** The data are consistent with a single-site average structure, which is what the claim says.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a, Table I; C-005
- **Summary:** The single-site model fits the 20 K data with Rwp 6.5 % and RB 2.1 %.

### A-04: Second Pr site does not improve the fit

**Claim (verbatim).** "Introducing a second Pr(6h) site did not lead to any discernible improvement in the Rietveld refinement" (Sec. III, p. 3)

**Internal evidence.** Nothing from the two-site refinement is reported: no R factors, position, occupancy, displacement parameters or difference plot.

**Literature.** Cao et al. place 7 % of Pr about 0.6 Å from 2d, from single-crystal XRD [C-002]; Kumar et al. find a split fraction at 0.85 Å [C-003].

**Alternatives.** A powder refinement may be unable to see a few percent of Pr moved by under 1 Å, because it correlates with the Pr displacement parameter. Nothing in the paper excludes this.

**Standard practice.** P-16: fit statistics for both models, fixed and refined parameters, and the fraction and displacement that would have been detected.

**Strongest reading.** The single-site fit is adequate. How much better or worse the two-site fit is cannot be read from the paper.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 3
- **Would settle it:** Report the two-site refinement, started at the Ref. 15 coordinates, and a simulated detection limit for a 7 % split site with this HRPT data set.
- **Summary:** No two-site R factors, coordinates, occupancy or difference curve are given.

### A-05: Trial model places Pr unrealistically close to Al

**Claim (verbatim).** "this model introduces an additional structural position at an unrealistically short distance of 1.59 from a neighbouring Al site" (Sec. III, p. 3)

**Internal evidence.** The refined coordinates of the extra site are not given, so the 1.59 (unit missing, presumably Å) cannot be recomputed.

**Literature.** Cao et al.'s Pr2 site is 6h (0.271, 0.729) with occupancy 0.024(3), about 0.6 Å from 2d (published version) [C-002]. With the paper's lattice parameters and Table I positions I compute its nearest Al at 2.62 Å (the 2b site; 2d itself is 3.23 Å away).

**Alternatives.** A refinement that drifts to a position about 1.6 Å from 2d has found something other than the proposed site, for example a correlated or false minimum.

**Standard practice.** P-16: test the published position with coordinates fixed or restrained.

**Strongest reading.** The refinement the authors ran may well be unphysical, but that does not show the published off-centre position is.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 3; C-002
- **Would settle it:** Give the trial coordinates, and repeat with the Ref. 15 position fixed and only the occupancy free.
- **Summary:** No coordinates are given, and the position proposed in Ref. 15 is 2.6 Å, not 1.59 Å, from the nearest Al.

### A-06: No conclusive evidence for the proposed off-centering

**Claim (verbatim).** "We therefore find no conclusive evidence for the proposed Pr-site off-centering within the sensitivity of our measurements." (Sec. IV, p. 8)

**Internal evidence.** Rests on A-04 and A-05. The sensitivity referred to is not stated as a fraction or a displacement. The conclusion adds that a small occupancy was in fact refined.

**Literature.** The off-centering was found by single-crystal XRD [C-002, C-003], which the paper's powder data are not shown to match in sensitivity.

**Alternatives.** A 0.6 Å split at a few percent may be invisible here; differences between powder and floating-zone samples may also be real.

**Standard practice.** P-16: detection limit.

**Strongest reading.** The powder neutron data do not require a second Pr site. They neither establish nor exclude the reported fraction and displacement.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III and IV; C-002, C-003
- **Would settle it:** An upper limit on the 6h occupancy at the Ref. 15 position, with uncertainty.
- **Summary:** The data do not require a second site, but the sensitivity is never quantified, so they do not constrain the proposed 7 % split.

### A-07: No temperature-dependent structural change 20 to 1.8 K

**Check.** Fig. 1c shows no new reflections; it has residual spikes at the strongest peaks, which the text does not discuss, and no 1.8 K refinement or lattice parameters are given. No new peaks: supported. No structural change at any level: not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, p. 8
- **Would settle it:** Refined parameters at 1.8 K beside those at 20 K.
- **Summary:** Based on a difference curve only; no 1.8 K refinement is reported.

### A-08: Results do not support a coherent distortion

**Claim (verbatim).** "These results do not support a coherent crystallographic distortion as the origin of the proposed splitting of the Pr ground-state quasi-doublet [16, 17]." (Sec. IV, p. 8)

**Internal evidence.** No symmetry lowering is seen (A-07).

**Literature.** Kumar et al. describe random positional disorder of Pr between 2d and 6h [C-003]; the 2026 follow-up keeps the same picture [C-007].

**Alternatives.** A random local displacement leaves the average symmetry unchanged and is what was proposed.

**Standard practice.** Local probes (pair distribution function, EXAFS) or diffuse scattering would test local displacement.

**Strongest reading.** No coherent distortion is seen; this does not bear on the proposal of Ref. 16 as that reference states it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV; C-003, C-007
- **Would settle it:** A pair-distribution-function analysis of the Pr environment.
- **Summary:** True as far as it goes, but Ref. 16 proposes random two-site occupancy, not a coherent distortion.

### A-09: About half Mg at one 4f site

**Check.** Table I: 0.51(1)/0.49(1). Neutrons separate Mg (b = 5.38 fm) from Al (3.45 fm) (recalled textbook values). Li et al. report 0.5/0.5 [C-005]; Gao et al.'s single-crystal neutron data on CeMgAl11O19 give 0.40/0.60 on the corresponding site, plus disorder elsewhere [C-014].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I; C-005, C-014
- **Summary:** Table I gives 0.51(1)/0.49(1), matching the charge-balance value and neutron contrast Al/Mg.

### A-10: No magnetic Bragg peaks down to 1.8 K

**Claim (verbatim).** "reveals no detectable magnetic Bragg reflections down to 1.8 K" (Abstract, p. 1)

**Internal evidence.** Fig. 1b,c: no new reflections.

**Literature.** Ma et al. report no magnetic Bragg peaks at 55 mK in single-crystal INS [C-001].

**Alternatives.** Very small or short-range moments would not be seen; the claim says 'detectable'.

**Standard practice.** An ordered-moment upper limit would be good to have (optional).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b,c; C-001
- **Summary:** The 1.8 K minus 20 K difference shows no new reflections.

## Group A summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
