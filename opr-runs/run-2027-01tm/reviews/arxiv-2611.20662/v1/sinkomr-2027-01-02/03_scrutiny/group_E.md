# Group E: Weyl topology and anomalous Hall calculation

### E-01: Magnetic Weyl semimetal

**Claim (verbatim).** "Nd4Sb3 is established as a highly spin-polarized magnetic Weyl semimetal" (Abstract; Sec. V)

**Internal evidence.** Calculated nodes in a non-centrosymmetric ferromagnet, many within 0.2 eV of EF, with many other bands crossing EF (Fig. 9), and measured effective carrier densities of 10^21-10^22 cm^-3. No spectroscopy or chiral-anomaly transport.

**Literature.** No independent study of Nd4Sb3 topology was opened.

**Alternatives.** Band crossings are generic in such structures; their presence does not make transport Weyl-dominated.

**Standard practice.** ARPES or quantum oscillations (P-13).

**Strongest reading.** DFT+U predicts Weyl crossings near EF in metallic Nd4Sb3.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 10, Tables S-II, S-III; Fig. 2d
- **Would settle it:** ARPES or a converged, symmetry-checked node search plus measured band structure.
- **Summary:** DFT predicts Weyl crossings; nothing measures them, and the compound has a high carrier density.

### E-02: Weyl points, FM

**Check.** The 84 entries have 42 of each chirality. With M along [001], two-fold z rotation and four-fold roto-inversion must map nodes onto nodes. Reviewer check: 16 of 84 have no two-fold partner within 0.006 Å^-1 and 3 meV, and 8 still none within 0.025 Å^-1 and 20 meV. So the search is incomplete or symmetry is broken in the Hamiltonian.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables S-II, S-III
- **Would settle it:** A symmetry-complete node search on a symmetrized Wannier Hamiltonian.
- **Summary:** The tables list 42 pairs, but the set does not close under the magnetic symmetry.

### E-03: Weyl-point increase

**Claim (verbatim).** "increasing the number of Weyl-point pairs from 42 in the collinear ferromagnetic state to 115 in the non-coplanar state." (Abstract; Sec. IV.E.4; Sec. V)

**Internal evidence.** Tables S-II and S-III both list FM nodes. No table, search tolerance or energy window is given for Configuration-2. The node projections in Fig. 10 cannot be counted.

**Literature.** Not needed.

**Alternatives.** Lower symmetry splits degeneracies and can raise counts, but counts also depend strongly on search grid and tolerance.

**Standard practice.** Tabulated nodes and search parameters for both states (P-1).

**Strongest reading.** More inequivalent nodes are expected in a lower-symmetry state; the numbers cannot be checked.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Tables S-II, S-III, Fig. 10d
- **Would settle it:** Supply the Configuration-2 node table and search settings.
- **Summary:** The 115 pairs are not listed, and the FM count already fails a symmetry check.

### E-04: Surface states

**Check.** Fig. 10 shows surface spectral weight amid many bulk bands, but no feature is connected to specific projected nodes. Both are outputs of the same tight-binding model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 10
- **Would settle it:** Identify an arc terminating on two named nodes.
- **Summary:** No arc is traced between projected nodes of opposite chirality.

### E-05: AHC at the Fermi level

**Check.** Fig. 11a reads about 360 S/cm at µ = 0, roughly a third of experiment. The integration mesh is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 11
- **Summary:** Fig. 11a shows about 360 S/cm at EF.

### E-06: AHC agreement

**Claim (verbatim).** "Berry-curvature calculations yield an intrinsic anomalous Hall conductivity of ∼ 983 S cm−1 at the experimentally determined carrier concentration, closely reproducing the experimental intrinsic contribution of ∼ 990 S cm−1 ." (Abstract; Sec. IV.E.5; Sec. V)

**Internal evidence.** |ne| = 4.65×10^21 cm^-3 places µ near 0.19 eV (Configuration-2) and 0.16 eV (FM), about one added electron per formula unit relative to DFT. The measured single-band ne ranges from 3.9 to 25×10^21 cm^-3 between 15 and 50 K (Fig. 5a); 4.65 matches about 35 K and the temperature is not stated. At that µ, σyz ≈ 500 S/cm accompanies σxy ≈ 990, so the Hall vector has magnitude about 1100 S/cm, and a polycrystal measures an orientational average, not one component. σ changes by hundreds of S/cm over 0.02 eV. Experiment is uncertain by tens of percent (G-05).

**Literature.** Not needed.

**Alternatives.** Choosing another measured temperature gives another filling and value; FM gives 968.

**Standard practice.** A justified filling, powder average, and uncertainty on both sides (P-28).

**Strongest reading.** The computed intrinsic AHC reaches the experimental order of magnitude for fillings 0.1-0.2 eV above the DFT Fermi level.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 11, Fig. 5a, Fig. 5c
- **Would settle it:** Determine the filling independently (quantum oscillations or ARPES) and compare the polycrystal-averaged tensor.
- **Summary:** The match holds for one chosen density and one tensor component, after a large rigid shift.

### E-07: Two independent quantities

**Check.** The carrier density is the input that selects µ; only the conductivity is then compared. The calculated density does not independently agree: at the DFT Fermi level it is 2.5×10^20 cm^-3 of the opposite sign, about 20 times smaller than the value adopted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 11
- **Would settle it:** An independent determination of the Fermi level.
- **Summary:** The density was used to choose µ, so it is not a second agreement.

### E-08: Which state fits

**Check.** A 15 S/cm difference is far below the uncertainty of the experimental value and of reading a steeply varying curve.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 11
- **Summary:** 983 against 968 S/cm cannot discriminate.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-03, E-06
- Registry changes made in this phase: none
