# Group F: Weyl-semimetal interpretation and significance

### F-01: ε-FeSi is a Weyl semimetal

**Claim (verbatim).** "The above observations establish ε-FeSi as a Weyl semimetal" (abstract)

**Internal evidence.** The two observations offered are the AHE scaling (D-03: does not identify a mechanism, and comes from a parallel channel rather than the bulk) and the PHE/AMR (E-03: wrong sign for the chiral anomaly). The paper's own resistivity shows an activation gap (36 meV, p. 3; 66 meV from R_H, p. 5), and p. 9 calls FeSi a "chiral insulator". A semimetal with Weyl nodes at the Fermi level has no such gap.

The paper itself says the low-energy spectrum needs revisiting to find what would let E_F approach the Weyl nodes (p. 9). Nodes away from E_F, which B20 band structures allow, would not make this material a Weyl semimetal or support the transport evidence offered.

**Literature.** ARPES and DFT in [17] find an insulating bulk and no topological Fermi arcs near the Fermi level [C-007]. [7] describes the conducting film surface as not a symmetry-protected topological-insulator or Weyl state [C-001]. Multifold and Weyl-type crossings away from the Fermi level are expected in B20 compounds; that is not a Weyl semimetal in transport.

**Alternatives.** Insulating bulk plus a magnetic metallic surface or interface layer, which accounts for the resistivity, the hysteretic AHE and an ordinary AMR/PHE.

**Standard practice.** Band-structure or spectroscopic evidence of nodes near E_F, or quantum oscillations, plus transport of the right sign (P-9, P-10).

**Strongest reading.** The transport data do not decide the bulk band topology.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: pp. 3, 5, 9; Fig. 4; C-007
- **Would settle it:** Spectroscopy showing Weyl nodes within k_BT of E_F in these films.
- **Summary:** An activated insulator with a conducting surface is not shown to be a Weyl semimetal, and the chiral-anomaly sign is reversed.

### F-02: Weyl-point separation 0.36

**Claim (verbatim).** "estimating the effective Weyl-point separation as (k+W–k–W)/(2π)≈0.36" (abstract)

**Internal evidence.** The paper writes σ_xy = (e²/h)(k₊ − k₋)/2π (p. 9) and obtains 0.36 = 14 µS / 38.7 µS: the sheet conductance in units of e²/h. Units: for a 3D Weyl semimetal σ_xy is in S/m and equals (e²/h)·Δk/2π with Δk in m⁻¹ [C-011]. The 2D sheet value is the 3D one times d, so Δk/2π = σ_sheet/((e²/h)·d). For d = 65 nm this is 5.6×10⁻³ nm⁻¹, or 0.0025 in units of 2π/a (a = 0.447 nm, from the paper's XRD assuming Cu Kα): about 145 times smaller than 0.36. If instead the signal is from a surface layer of thickness t, the result scales as 1/t and needs that layer to be a 3D Weyl semimetal. A dimensionless 0.36 would apply only to a single 2D layer, where "Weyl-point separation" in a 3D bulk has no meaning. The authors could say the number refers to one atomic conducting layer (a case they use only for current density, p. 8): with d equal to the lattice constant, Δk is indeed 0.36 of 2π/a. The paper assigns the Weyl state to the bulk spectrum (p. 7) and states no such layer. The formula also assumes the Fermi level at the nodes and presumes F-01.

**Literature.** [C-011] gives the formula with the momentum separation, and σ_xy = e²/(h·d) per layer only when d is the stacking period. [25], cited for the formula, could not be opened [C-014].

**Alternatives.** Not applicable.

**Standard practice.** Dimensional check (P-14), uncertainty (P-3).

**Strongest reading.** The measured sheet anomalous Hall conductance is 0.36 e²/h.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 9; C-011
- **Would settle it:** Nothing short of a model of which layer carries the signal and evidence of nodes there.
- **Summary:** The formula needs a length that was omitted; 0.36 is just σ_sheet in units of e²/h.

### F-03: k₊ = −k₋/3

**Claim (verbatim).** "that corresponds to momentum location k+W=–k–W/3" (p. 9)

**Internal evidence.** Asserted. A separation fixes k₊ − k₋, not each position; no relation between k₊ and k₋ follows. In a cubic lattice with time reversal broken only by magnetisation no reason is given for k₊ ≠ −k₋ of this ratio.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** A derivation (P-14).

**Strongest reading.** None.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9
- **Would settle it:** The derivation.
- **Summary:** Does not follow from a separation.

### F-04: First direct demonstration of the predicted Berry phase

**Claim (verbatim).** "this is the first direct experimental demonstration of non-vanishing Berry phase in the chiral insulator FeSi predicted more than ten years ago [18]" (p. 9)

**Internal evidence.** The AHE of D-03.

**Literature.** The Berry phase predicted in [18] is a Zak-type phase of the insulating ground state, linked by its authors to electric polarisation in an applied field, and is not what a zero-field Hall effect measures [C-002]. Hysteretic Hall signals attributed to a Berry-phase-related surface state of FeSi films were reported in 2021 [C-001].

**Alternatives.** As D-03.

**Standard practice.** P-11.

**Strongest reading.** An anomalous Hall signal in polycrystalline FeSi films.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-002, C-001
- **Would settle it:** A measurement of the quantity [18] predicts (polarisation response).
- **Summary:** The cited prediction concerns a different quantity, and priority is not shown.

### F-05: Synthesis on Si

**Check.** Figs. 1a, S1–S3 show a polycrystalline B20 FeSi film formed on Si(100) by Fe deposition and 400 °C annealing, with the impurity caveat of A-02. One film; reproducibility not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The route and its product are documented.

## Group F summary

- Verdicts: 1 Supported, 0 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
