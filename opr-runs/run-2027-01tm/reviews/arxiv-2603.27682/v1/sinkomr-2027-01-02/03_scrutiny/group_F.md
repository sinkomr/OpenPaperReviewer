# Phase 3: Group F, Electronic structure

### F-01: Quasi-2D bands

**Check.** Fig. 5a,b shows weak dispersion along Gamma-A for many bands, though others disperse along L-H and H-A. Consistent with the measured anisotropy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a,b
- **Summary:** Qualitatively consistent.

### F-02: Orbital character

**Check.** Fig. 5a-c shows V2 weight dominant near E_F with smaller V1 weight (about 5 of about 36 states/eV).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a-c
- **Summary:** Follows from the projections shown, for the nonmagnetic state.

### F-03: Topological flat bands at E_F

**Claim (verbatim).** "the topological flat bands at the Fermi level" (Abstract; p. 7)

**Internal evidence.** Fig. 5b shows bands that are nearly flat along parts of Gamma-M-K-Gamma-A within about +/-0.1 eV of E_F and disperse by roughly 0.2 eV elsewhere (L-H). No Wilson loop, symmetry-indicator or Chern/Z2 analysis is shown, and spin-orbit coupling is not mentioned. 'Topological' is carried over from the ideal model. The calculation is nonmagnetic, while the material is magnetic below 47 K and shows moments above.

**Literature.** Sethi et al. find topological flat bands in an ideal diatomic kagome model material [C-006]; that does not transfer automatically. Regnault et al. classify flat-band topology explicitly [C-012]. In a vortex-ordered DFT state a nearly flat band sits about 200 meV below E_F (its authors still speak of flat bands near the Fermi level) [C-003]; Zhao et al.'s AFM calculation gives a DOS dip at E_F [C-002].

**Alternatives.** The high DOS may come from ordinary narrow d bands; magnetic order may move them.

**Standard practice.** P-16.

**Strongest reading.** The nonmagnetic calculation has V2-derived narrow bands near E_F.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a-c; C-003; C-006; C-012
- **Would settle it:** Topological analysis of the computed bands with SOC, and ARPES.
- **Summary:** Narrow bands near E_F appear in nonmagnetic DFT; their topology is not shown.

### F-04: Bipartite kagome model

**Claim (verbatim).** "the latter of which are generated from the V2 sublattice in terms of a bipartite kagome model" (Abstract; p. 7, Fig. 5d-f)

**Internal evidence.** Fig. 5d-f compares the V2 net with a twisted diatomic kagome lattice and a schematic band structure at t2/t1 of about 0.75. Only a visual comparison is made; no hoppings are extracted. V1 is omitted although V1-V2 (3.054 A) is shorter than either V2-V2 distance. The paper lists these deviations itself.

**Literature.** The diatomic kagome lattice and its two sets of kagome bands are described in [C-006].

**Alternatives.** Other tight-binding models (e.g. the full V1+V2 net used by Zhao et al. [C-002]) also produce flat bands.

**Standard practice.** Wannier downfolding with fitted t1, t2 and a quantitative overlay (P-16).

**Strongest reading.** The V2 net topologically resembles a diatomic kagome lattice and the DFT bands have some matching features.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Table S1; C-002; C-006
- **Would settle it:** Wannier-fit hoppings compared with the model bands.
- **Summary:** The mapping is a qualitative resemblance, not a demonstrated origin of the flat bands.

### F-05: Correlated behaviour due to flat bands

**Claim (verbatim).** "These correlated electron behaviors are associated with the topological flat bands at the Fermi level" (Abstract)

**Internal evidence.** Large gamma and magnetism are measured; narrow bands near E_F are computed for a nonmagnetic state. No experiment probes the bands, and no calculation varies them to test the link. The pressure comparison (10 GPa) changes many things at once.

**Literature.** Magnetic-state calculations give other pictures of the states at E_F [C-002, C-003].

**Alternatives.** Hund's coupling in multiorbital V d states, local moments on V2, or proximity to magnetic order would give correlations without flat bands being essential.

**Standard practice.** ARPES, or a correlated calculation (DFT+DMFT) (P-5).

**Strongest reading.** A high V2-derived DOS near E_F makes the link plausible.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 5; C-002; C-003
- **Would settle it:** ARPES of the bands at E_F and their mass enhancement.
- **Summary:** The association is plausible but untested.

### F-06: V1 delocalisation at 10 GPa

**Claim (verbatim).** "the DOS of V1 at EF becomes negligibly small, suggesting full delocalization of V1 electrons." (p. 7, Fig. 5g,i)

**Internal evidence.** Fig. 5i: V1 DOS at E_F falls from about 5 to about 2.3 states/eV; V1's share of the total falls from about 14% to 10%. That is a reduction, not a negligible value.

**Literature.** None.

**Alternatives.** Redistribution of V1 weight away from E_F by broader bands; 10 GPa uses a relaxed PBEsol structure while ambient uses the measured one.

**Standard practice.** Same relaxation scheme at both pressures.

**Strongest reading.** V1 weight at E_F is roughly halved.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c,i
- **Would settle it:** Compare orbital DOS from structures relaxed the same way.
- **Summary:** V1 DOS at E_F is halved, not negligible.

### F-07: Agreement with Pauli paramagnetism

**Claim (verbatim).** "is even smaller than that of CsV3Sb5,20 consistent with the Pauli-paramagnetic state (Fermi liquid) observed experimentally." (p. 7)

**Internal evidence.** 8.12 states/eV per V3 unit is below the about 10 states/eV quoted for CsV3Sb5. But no susceptibility or any magnetic measurement under pressure appears in the paper, so no Pauli-paramagnetic state was observed. Transport goes only to 9 GPa, where alpha is 3.2, which does not itself show a Fermi liquid.

**Literature.** Ortiz et al. give g(E_F) of about 10 states/eV per cell for CsV3Sb5 [C-011].

**Alternatives.** Not applicable.

**Standard practice.** P-8.

**Strongest reading.** The computed DOS at 10 GPa is lower than at ambient and below the CsV3Sb5 value.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 6-8; C-011
- **Would settle it:** Magnetisation or NMR under pressure.
- **Summary:** No paramagnetic state was measured under pressure.

### F-08: Bare Sommerfeld coefficient

**Check.** pi^2 k^2 D/3 with D = 35.86 states/eV gives 84.5 mJ/(mol K^2), matching 84.6. The printed formula reads pi where pi^2 is needed, a typographical slip.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 7
- **Summary:** The number is correct; the printed formula has a typo.

## Group F summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-03
- Registry changes made in this phase: none
