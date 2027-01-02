# Phase 3: Group B, Electronic structure

### B-01: Similar near-EF bands

**Claim (verbatim).** "Angle-resolved photoemission spectroscopy (ARPES) measurements show similar near EF bandstructures for GdAuSb and LaAuSb" (Abstract)

**Internal evidence.** Fig. 2a both have low density of states near EF with a maximum within 1 eV; Fig. 2b,c show a zone-centre pocket in both. GdAuSb data are noisier, at a different photon energy, and without a calculation.

**Literature.** Both are trivalent rare earths, so similar valence bands are expected (speculation, from electron count).

**Alternatives.** Similarity is what is expected; no ordinary alternative changes it.

**Standard practice.** Same photon energy or matched kz would be better (P-14).

**Strongest reading.** Qualitatively similar, as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** Qualitative resemblance near EF is visible.

### B-02: Rigid band shift

**Claim (verbatim).** "plus a rigid band shift for GdAuSb towards more hole-like behavior" (Abstract)

**Internal evidence.** The case is two hand-placed guide lines in Fig. 2b (−2.0 and −1.2 eV). In Fig. 2a the maxima are La 0.9, 2.0, 5.3, 7.0 eV and Gd 0.65, 2.35, 4.85, 7.3 eV: differences of both signs, each ≤0.5 eV. I digitized the two curves and cross-correlated them (0–4 eV): best rigid shift 0.0–0.05 eV (r ≈ 0.6–0.7); at 0.9 eV in either direction r ≤ 0.

**Literature.** No source needed.

**Alternatives.** Different photon energies (340 and 433/493 eV) change kz and cross-sections, which can move apparent features in Fig. 2a and 2b; matching of features by eye in Fig. 2b.

**Standard practice.** A rigid shift needs several bands moving by the same amount at matched kz (P-14).

**Strongest reading.** Some features in the GdAuSb cut may sit closer to EF than apparently corresponding LaAuSb features.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 2b
- **Would settle it:** Energy-distribution-curve fits of several bands in both films at matched kz, with GdAuSb DFT.
- **Summary:** One pair of features differs by about 0.8 eV; the integrated spectra show no rigid 0.9 eV shift.

### B-03: Gd 4f at 9 eV

**Check.** Fig. 2a shows an intense peak near 9.1 eV present only for GdAuSb. The binding-energy table cited [14] was not opened.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A strong Gd-only peak at about 9.1 eV.

### B-04: No 4f hybridization expected

**Check.** Stated as an expectation. The large separation from EF makes direct mixing small; 4f moments still couple to carriers by exchange, which the paper uses later.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A hedged expectation consistent with the 9 eV separation.

### B-05: Quasi-2D LaAuSb bands

**Claim (verbatim).** "The calculation clearly demonstrates the quasi-2D nature of the LaAuSb bandstructure, as shown by the minimal dispersion along kz ." (p. 2, Fig. 2b)

**Internal evidence.** Fig. 2b overlay: near zone centre and near EF the kz spread is small, but bands at larger k spread by about 0.5 eV (for example between −3.0 and −3.6 eV, and −0.4 and −1.2 eV).

**Literature.** Ref. [10] places a Dirac cone along Γ–A [C-001], which implies some dispersion along kz.

**Alternatives.** None.

**Standard practice.** Quote bandwidths along Γ–A.

**Strongest reading.** Dispersion along kz is modest for the states near the zone centre close to EF.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** Plot the calculated bands along Γ–A.
- **Summary:** Several calculated bands disperse by several tenths of an eV with kz.

### B-06: kz broadening in zone units

**Claim (verbatim).** "or roughly 0.27π/c for LaAuSb." (p. 2)

**Internal evidence.** π/c = π/16.83 Å = 0.187 Å⁻¹, so 0.1/0.187 = 0.54; 0.27 is the fraction of 2π/c. The Fig. 2 caption also puts A at kz = 0.385 Å⁻¹, about twice π/c for either compound (0.187, 0.193 Å⁻¹).

**Literature.** c from Ref. [10] [C-001].

**Alternatives.** A half-cell convention for c would give π/c = 0.385 Å⁻¹, but the paper defines the doubled cell.

**Standard practice.** Use one cell convention (P-9).

**Strongest reading.** Broadening is about half of Γ–A.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2, Fig. 2 caption
- **Would settle it:** Correct the numbers and check which kz planes were plotted.
- **Summary:** 0.1 Å⁻¹ is 0.54 π/c for c = 16.8 Å.

### B-07: Agreement with broadened DFT

**Claim (verbatim).** "The resulting kz -broadened ARPES measurement displays excellent agreement with the broadened DFT calculation." (p. 2)

**Internal evidence.** Fig. 2b overlays unbroadened bands at discrete kz. In Fig. 2c the panels labelled with photon energies look like data, yet the caption says the colour plots are DFT; no comparison of a broadened map with a measured map is identifiable. The next sentence reports a pocket the calculation misses.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Show the kz-integrated calculation with the same colour scale.

**Strongest reading.** Several measured features follow calculated LaAuSb bands.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c
- **Would settle it:** Side-by-side broadened DFT map and data, correctly captioned.
- **Summary:** No broadened calculation is shown beside the data.

### B-08: Surface state

**Claim (verbatim).** "We attribute this bright feature to a surface state that is not captured by the bulk DFT calculation, but we were unable to experimentally confirm this" (p. 2)

**Internal evidence.** No photon-energy dependence or slab calculation.

**Literature.** None.

**Alternatives.** kz-broadened bulk states, Fermi-level offset in the calculation, or off-stoichiometry doping.

**Standard practice.** Photon-energy scan or slab DFT.

**Strongest reading.** A pocket is observed that the bulk calculation as plotted does not reproduce.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2
- **Would settle it:** Slab calculation or photon-energy dependence.
- **Summary:** An attribution the paper itself says it could not confirm.

### B-09: Dirac crossing near −2 eV

**Claim (verbatim).** "we observe evidence of the expected topologically nontrivial band crossing in LaAuSb [10] near -2 eV" (p. 2)

**Internal evidence.** The cut shown is Γ–M; no topological analysis of a −2 eV feature is given.

**Literature.** Ref. [10]: "there is bulk Dirac cone approximately 0.1 eV below the Fermi level in the Γ–A direction" [C-001]; Ref. [11] repeats that it is within 100 meV of EF [C-002].

**Alternatives.** The −2 eV feature is an ordinary band extremum or crossing of other bands.

**Standard practice.** Identify the crossing in the calculation and measure its dispersion along kz.

**Strongest reading.** A band feature is seen near −2 eV; it is not the crossing predicted in Ref. [10].

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; C-002
- **Would settle it:** Symmetry-labelled calculation identifying any protected crossing near −2 eV.
- **Summary:** Ref. [10] puts the LaAuSb Dirac cone about 0.1 eV below EF, along Γ–A.

### B-10: Size of the shift

**Claim (verbatim).** "shifting up in energy in the Gd-containing compound by roughly 0.9 eV to around -1.1 eV." (pp. 2–3, Fig. 2b)

**Internal evidence.** Read from Fig. 2b: −2.00 and −1.22 ± 0.05 eV; text says −1.1 eV and 0.9 eV. No fit.

**Literature.** None.

**Alternatives.** Feature assignment by eye.

**Standard practice.** Fit the features and give uncertainty (P-2).

**Strongest reading.** About 0.8 eV between the two marked features.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** Fitted peak positions.
- **Summary:** The guide lines drawn are at −2.0 and −1.2 eV, a difference of 0.8 eV.

### B-11: GdAuSb cylindrical Fermi surface

**Claim (verbatim).** "as seen in Figure 2, the GdAuSb compound exhibits a quasi-cylindrical Fermi surface" (p. 4)

**Internal evidence.** Fig. 2c gives a single in-plane GdAuSb map at 433 eV. The kz-dependent and DFT panels are not identified as GdAuSb; no GdAuSb calculation exists in the paper.

**Literature.** None.

**Alternatives.** A three-dimensional pocket gives the same single-energy map.

**Standard practice.** Photon-energy dependence or GdAuSb DFT.

**Strongest reading.** GdAuSb has a zone-centre Fermi pocket.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** Photon-energy dependent Fermi maps of GdAuSb.
- **Summary:** GdAuSb was mapped at one photon energy, with no calculation.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-11
- Registry changes made in this phase: none
