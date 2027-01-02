# Phase 3: Group D: Negative magnetoresistance and the nodal ring

### D-01: NMR only for B along the chain

**Check.** ρyy falls from about 0.145 mΩ cm at 2.7 T to 0.092 mΩ cm at 9 T for By, and rises for Bx and Bz. The number of crystals is not stated (P-12).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Fig. 4a shows it directly, with Bx and Bz as comparison directions.

### D-02: Charge puddles excluded

**Check.** [C-009] reports nearly direction-independent negative MR from disorder, including the transverse geometry. Fig. 4a is strongly directional, which argues against that mechanism. It does not address current jetting (D-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-009
- **Summary:** The mechanism of reference 54 is nearly isotropic, unlike Fig. 4a.

### D-03: Calculated nodal ring

**Check.** Calculated with a Zeeman term and the fitted g. Fig. 4c puts WP2 at kz ≈ 0.197 and 0.079 A^-1 (separation 0.118) at 4 T, while Fig. 5c shows about 0.212 and 0.072 (0.140): the two disagree by about 0.02 A^-1, beyond reading error.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d
- **Summary:** A mirror-protected ring under a Zeeman field normal to the mirror is shown.

### D-04: Ring points act as Weyl pairs

**Claim (verbatim).** "the WNR can be disassembled into infinite WP pairs, and its transport behavior falls into the same theoretical region of WPs" (Results, p. 6; Fig. 4c,e)

**Internal evidence.** No calculation of chirality or Landau levels is shown; "+" and "-" are assigned by side of the ring. By the paper's own criterion, opposite sides only about 0.003 A^-1 apart are fully mixed above about 0.6 T (1/l_B = 0.003 A^-1).

**Literature.** A line node is characterised by a winding number around the line [C-012]; monopole charge belongs to point nodes or to specially charged rings [C-013], and the paper shows neither. [C-005] treats separate Weyl points in TaAs-family crystals, not rings. [C-011] attributes its longitudinal NMR to a Dirac node split into Weyl nodes, not to a line node.

**Alternatives.** NMR from other mechanisms (D-05, D-06).

**Standard practice.** Topological charge shown by calculation (P-18).

**Strongest reading.** The Zeeman model has a ring of band contacts around which the Berry phase is π.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6; Fig. 4c; C-012; C-013; C-005; C-011
- **Would settle it:** A calculation of the Landau spectrum for the ring under By showing chiral zeroth levels with a net spectral flow, or of the Berry monopole charge of any segment.
- **Summary:** A mirror-protected nodal ring carries a winding (Berry-phase) invariant, not a pair of monopole charges at each point.

### D-05: NMR is the chiral anomaly of the ring

**Claim (verbatim).** "Our 𝜌𝑦𝑦 (𝐵) results and calculations agree with each other, demonstrating the formation of WNR by My protection as depicted in Fig. 1c and the consequent NMR" (Results, p. 6; abstract)

**Internal evidence.** Observed: NMR for B ∥ I only (D-01), and a 4-fold rise of σyy from about 5.5e3 to 21e3 S/cm by 21.5 T (Fig. 5a). The calculation shows a ring, not a transport coefficient, so "agree with each other" is not a quantitative comparison. The data follow B^2, not the linear law of Eq. (2) (D-08); the paper attributes this to an unmeasured field-dependent relaxation time.

**Literature.** Current jetting can produce negative longitudinal MR and needs a direct test [C-014, C-015]. In the quantum limit, ionized-impurity scattering gives σ ∝ B^2 negative MR in ordinary three-dimensional metals without Weyl nodes [C-016]: the same B^2 form as Fig. 5a. [C-001] gives σ ∝ B in the ultra-quantum limit for Weyl valleys.

**Reply from the paper.** Fig. 3a draws current and voltage electrodes as strips across the whole width, which would reduce in-plane current jetting; the onset after the quantum limit (D-07) and the directionality (D-01) also fit the anomaly. The drawing is a schematic with contacts on the top face only, so redistribution through the thickness is not excluded, and D-07 and D-01 do not separate the anomaly from the quantum-limit mechanism of [C-016].

**Alternatives.** (1) Current jetting: not tested. (2) Quantum-limit impurity scattering [C-016]: not discussed, and it matches the observed B^2. (3) Disorder or puddles: argued against (D-02).

**Standard practice.** A squeeze test or equivalent, several crystals and contact geometries (P-13), and the expected field law (P-14).

**Strongest reading.** A large negative longitudinal magnetoresistance along the chain is observed; the chiral anomaly is one possible cause.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-04, D-06
- **Basis:** paper: Figs. 4a, 5a; Eq. (2); C-001; C-014; C-015; C-016
- **Would settle it:** Squeeze test on several crystals and contact layouts; angle and temperature dependence against quantum-limit models including ionized-impurity scattering.
- **Summary:** Longitudinal NMR alone does not identify the chiral anomaly; the leading ordinary explanations are untested.

### D-06: Anisotropy shows NMR is intrinsic

**Claim (verbatim).** "Detailed angle-dependent 𝜌𝑦𝑦 curves under different magnetic field are shown in Fig. S13, indicating the narrow angular window for NMR." (Results, p. 6)

**Internal evidence.** Fig. S13 was not available. Calculation (reasoning): current jetting grows with μB and with alignment of B to the current, so a narrow angular window does not separate it from the anomaly [C-014]. Carrier mobility is not reported.

**Strongest reading.** The NMR is confined near B ∥ I (as stated).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: p. 6; C-014
- **Would settle it:** Fig. S13 plus a squeeze test (spine and edge voltage probes).
- **Summary:** Data not available; a narrow window is also what current jetting gives.

### D-07: NMR onset follows the quantum limit

**Check.** The coincidence is visible in Fig. 4a. At 20 and 50 K (Fig. 5a) the positive magnetoconductance starts from B0 where quantum-limit arguments were not repeated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b
- **Summary:** The resistivity maximum coincides with the last oscillation.

### D-08: Linear-in-B law for the quantum limit

**Check.** [C-001] Eq. (23) gives σ = e^2 τ v/(4π^2 ħ l_B^2), that is e^3 v τ B/(4π^2 ħ^2 c). Eq. (2) has no velocity and is dimensionally incomplete as printed. The paper acknowledges that the fit is parabolic.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (2); C-001
- **Would settle it:** Correct the formula and use a law the data follow.
- **Summary:** The linear law is standard, but Eq. (2) as printed omits the Fermi velocity and the data are fitted with B^2.

### D-09: Low-field cusp is weak antilocalization

**Check.** The cusp appears for all three field directions at 2 K (Fig. 4a), as expected for antilocalization in a strong spin-orbit system. No fit is shown; cited references were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** A sharp positive cusp at all field directions is the usual signature.

## Group D summary

- Verdicts: 5 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05
- Registry changes made in this phase: none
