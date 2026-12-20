# Phase 3, Group B: Electronic-structure calculations

Passages re-read: Results p. 5 (calculation paragraph); Discussion p. 12; Fig. 1b, 1c, 1d (cropped at 400 dpi). The calculation settings (code, functional, spin-orbit coupling, k-mesh) are not in the main text.

### B-01: Flat band segments and van Hove singularities near E_F

**Check.** Fig. 1b shows the two bands that cross E_F running nearly flat within about ±0.05 eV along parts of R-X-M-R, and Fig. 1c shows sharp DOS peaks within a few tens of meV of E_F. Both are consistent with the text. An independent calculation also finds "flat electron-like and hole-like bands" near M contributing to a DOS peak at the Fermi level [C-002]. The same bands disperse by about 0.2 eV towards Γ, so "flat" describes segments, as the sentence says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 1b and 1c show flat band segments and DOS peaks within tens of meV of the Fermi level, as an earlier calculation also found.

### B-02: Calculated γ = 35.2 mJ mol^-1 K^-2

**Claim (verbatim).** "The electronic specific heat coefficient is estimated to be γ = 35.2 mJ mol−1 K−2." (Results, p. 5)

**Internal evidence.** With the conversion N(E_F) = 0.4242 γ states/eV per formula unit (γ in mJ mol^-1 K^-2), 35.2 corresponds to 14.9 states/eV per formula unit, or 29.9 per unit cell of two formula units. The total DOS at E_F read from Fig. 1c is 30 to 45 states/eV, compatible with the per-cell value if the plot is per cell (the figure does not say). No uncertainty is given, and E_F lies within about 0.01 eV of a sharp peak, so the value is sensitive to the position of E_F and to the smearing used.

**Literature.** Other calculations for the same compound differ by a large factor: an LDA calculation gives "around 27 states/eV-formula unit" at the Fermi level [C-002], which is γ = 63.6 mJ mol^-1 K^-2 by the same conversion, 1.8 times the present value; the same work finds 11.4 states/eV per formula unit with LDA+U. Another paper refers to a measured γ "a factor of 5 larger than that from the band structure calculations" [C-007].

**Alternatives.** Not applicable.

**Standard practice.** A stated functional, spin-orbit treatment and convergence, and a sensitivity estimate when E_F sits on a DOS peak (P-2, P-3). The value is used only through the ratio in B-03.

**Strongest reading.** The authors' calculation gives 35.2 mJ mol^-1 K^-2; calculated values for this compound range from about 21 to 64 depending on the calculation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; Results p. 5; C-002; C-007
- **Would settle it:** the calculation settings, the DOS per formula unit at E_F, and its variation for a shift of E_F by ±10 meV.
- **Summary:** The value is consistent with Fig. 1c, but it has no uncertainty and published band values for the same compound differ from it by up to a factor 1.8.

### B-03: Measured γ three times the calculated value, hence strong correlations

**Claim (verbatim).** "the experimental specific coefficient is 3 times larger than the calculated value, indicating strong electron correlations in this material" (Results, p. 5)

**Internal evidence.** The arithmetic holds: 113/35.2 = 3.2. The inference needs two more steps the paper does not take. First, the denominator is uncertain by about a factor 1.8 (B-02): with the LDA value of [C-002] the ratio is 113/63.6 = 1.8 (other papers quote ratios of up to 5, G-05). Second, electron-phonon coupling alone enhances γ by 1 + λ, and the paper's own Fig. 2i gives λ = 0.57 for x = 0, a factor 1.57. What is left for electron-electron correlations is therefore between 1.8/1.57 = 1.1 and 3.2/1.57 = 2.0.

**Literature.** [C-002] reads its ratio of 46/27 = 1.7 as an electron-phonon λ of 0.7, "slightly larger" than its McMillan estimate, that is, as needing no further enhancement. The introduction's "3-5 times" is judged in G-05.

**Alternatives.** Electron-phonon enhancement (quantified by the paper's own λ); an underestimated band DOS because E_F lies on a peak. Neither is discussed.

**Standard practice.** Compare with 1 + λ before assigning the remainder to correlations, and carry the uncertainty of the calculated value (P-4, P-7, P-16). The claim needs both.

**Strongest reading.** The measured γ exceeds the two band values at hand by factors of 1.8 and 3.2, of which a factor 1.57 is accounted for by the electron-phonon coupling the paper itself derives. The remainder is a moderate enhancement whose size is not determined; strong correlations are not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Results p. 5; Fig. 2h, 2i; C-002
- **Would settle it:** a band γ with stated sensitivity, compared with γ/(1 + λ), or a direct mass measurement (quantum oscillations, ARPES, optical mass).
- **Summary:** The ratio is 3.2 with the authors' band value but 1.8 with a published one, and the paper's own λ = 0.57 already accounts for a factor 1.57.

### B-04: Strong topological phase, Z2 = (1; 011)

**Claim (verbatim).** "Our calculations reveal that the system is in a strong topological phase characterized by Z2 indices (1; 011), where v0 = 1 indicates nontrivial bulk topology." (Results, p. 5)

**Internal evidence.** The text adds: "v1 = 0 for the kx = π plane, while v2 = v3 = 1 for the ky = π and kz = π planes". Two statements in the same paragraph are inconsistent with this.

1. Symmetry. The structure is cubic, Pm-3m. Its threefold axis along [111] maps the plane kx = π onto ky = π and kz = π, with the Hamiltonian on them, so an invariant computed on one equals that on the others. v1 = 0 with v2 = v3 = 1 cannot belong to a Pm-3m crystal.
2. Gap. A Z2 index is defined for bands separated by a gap everywhere on the plane. The paper says the two bands at E_F show "pronounced degeneracy near the R point" and that the crossings "cannot be gapped" (B-05). R = (π, π, π) lies on all three planes. The band manifold used is not stated.

**Literature.** The weak indices "can be interpreted as Miller indices" of a reciprocal-lattice vector, and the invariants are defined for insulators with a bulk gap [C-008].

**Alternatives.** Following Wannier charge centres through a degenerate manifold would give unsymmetrical indices; the paper gives no detail to tell.

**Standard practice.** State the band manifold and its gap on each plane; check the indices against the point group (P-27, P-2).

**Strongest reading.** None that keeps the stated indices; they are incompatible with the stated symmetry.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Results p. 4-5 (space group Pm-3m, weak indices, "enforced semimetal"); C-008
- **Would settle it:** the Wannier-charge-centre evolution on all six planes for a stated, gapped band manifold.
- **Summary:** Weak indices that differ between the symmetry-equivalent kx, ky and kz = π planes cannot occur in the stated cubic Pm-3m structure, and no gapped band manifold is identified.

### B-05: Enforced semimetal by symmetry analysis

**Claim (verbatim).** "conclusively identifies Rh17S15 as an enforced semimetal wherein the Fermi-level band crossings are symmetry-protected and cannot be gapped without breaking crystalline symmetries" (Results, p. 5)

**Internal evidence.** Fig. 1b shows two bands crossing E_F, with a degeneracy at R. The symmetry analysis itself (irreducible representations at the high-symmetry points, the compatibility relations, the electron filling) is described in one sentence and not shown. "Conclusively" therefore rests on an analysis the reader cannot see. The classification also sits uneasily beside B-04: a compound whose valence manifold cannot be separated by a gap is not at the same time a strong topological insulator phase with a defined Z2 set, and the paper does not explain how both hold.

**Literature.** [29] is the catalogue such classifications are taken from; its entry for this compound was not opened in this run, so agreement with it is not checked. A separate calculation with spin-orbit coupling reports "two Dirac cone-like band touchings" at the Fermi level [C-007], which is at least compatible with a semimetal.

**Alternatives.** Accidental (unprotected) crossings would look the same in Fig. 1b.

**Standard practice.** A table of irreducible representations or a database identifier (P-2, P-27).

**Strongest reading.** The calculated band structure is semimetallic with band crossings at E_F; that these are symmetry-enforced is asserted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; Results p. 5; C-007
- **Would settle it:** the irreducible representations at the high-symmetry points and the filling argument, or the catalogue entry.
- **Summary:** Fig. 1b shows a semimetal with crossings at the Fermi level; the symmetry analysis that would make them enforced is asserted, not shown.

### B-06: A Rh moment appears only for U ≥ 5 eV

**Claim (verbatim).** "a non-zero Rh magnetic moment only begins to emerge when a substantial Coulomb interaction U is included (U ≥ 5 eV)" (Discussion, p. 12)

**Internal evidence.** The evidence is Fig. S17 and S18, which were not available. The main text gives no magnetic configuration, no choice of sites and no functional.

**Literature.** [61] to [63] are cited for the method only.

**Alternatives.** Not assessable.

**Standard practice.** P-2, P-14: a value of U far from what is usual for the element should be justified; the paper gives no justification in the main text for 5 to 6 eV on Rh 4d states.

**Strongest reading.** Cannot be formed from the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Discussion p. 12 (Fig. S17, S18 not available)
- **Would settle it:** Fig. S17 and S18 with the calculation settings.
- **Summary:** The evidence is in supplementary figures that were not available.

### B-07: The DFT+U result supports correlation-driven local moments

**Claim (verbatim).** "This finding strongly supports the notion that the local magnetic moments in Rh17S15 indeed originate from strong e-e correlations." (Discussion, p. 12)

**Internal evidence.** The argument is: without U the calculation gives no moment; a moment appears for U ≥ 5 eV; "To reproduce a magnetic moment comparable to the experimental value ... a large Coulomb U of ~6 eV is required". U is thus chosen so that the calculation returns the moment taken from experiment. A parameter fitted to an observation cannot then count as support for the origin of that observation. No independent estimate of U for Rh in this compound (constrained RPA, linear response, comparison with spectroscopy) is given, and the paper itself calls the required value "large". Read the other way, the result says that for any smaller U the calculation predicts non-magnetic Rh.

**Literature.** The paper cites no source for the appropriate U. The earlier LDA+U study of the same compound used U to compare densities of states and drew no conclusion about moments [C-002].

**Alternatives.** The measured Curie-Weiss moment may not sit on Rh at all (E-09); then no U is needed.

**Standard practice.** An independently justified U, and a comparison of the calculated spectrum with XPS or optical data at that U (P-7, P-14).

**Strongest reading.** DFT+U can be made to give a Rh moment of the experimental size if U is set near 6 eV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Discussion p. 12
- **Would settle it:** a first-principles estimate of U for Rh 4d in Rh17S15, or a probe that locates the moments (Rh NMR, XMCD at the Rh edge, polarised neutrons).
- **Summary:** U is tuned to about 6 eV to reproduce the measured moment, so the calculation cannot independently support a correlation origin of that moment.

### B-08: Correlations flatten the bands and enhance the DOS

**Claim (verbatim).** "When correlation effects are incorporated, the electronic bands become further flattened and shifted closer to the Fermi level, leading to a drastically enhanced electronic density of states and significantly increased effective electron masses." (Discussion, p. 12)

**Internal evidence.** No figure in the main text shows a band structure or DOS with U; the statement presumably refers to Fig. S18, not available.

**Literature.** The one earlier LDA+U calculation opened reports the opposite trend for the DOS at the Fermi level: "When strong correlations were taken into account in the calculations, the DOS at Fermi level decrease for both the compounds", from about 27 to 11.4 states/eV per formula unit for Rh17S15 [C-002]. The values of U may differ between the two calculations, so this is a discrepancy to be explained, not a refutation.

**Alternatives.** Not assessable.

**Standard practice.** P-2.

**Strongest reading.** Cannot be formed from the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Discussion p. 12 (no figure in the main text); C-002
- **Would settle it:** the DFT+U band structure and DOS at the U used, compared with the U = 0 result.
- **Summary:** No DFT+U band structure is shown in the main text, and an earlier LDA+U calculation reports a lower, not higher, DOS at the Fermi level.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04, B-08 (G-01); B-04, B-05 (G-08)
- Registry changes made in this phase: none
