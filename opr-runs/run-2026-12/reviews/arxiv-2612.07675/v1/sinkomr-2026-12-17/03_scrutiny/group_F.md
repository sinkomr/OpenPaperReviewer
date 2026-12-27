# Group F: Band-structure calculations

### F-01: MBJGGA non-magnetic gap of 27 meV, trivial order

**Check.** Fig. 6(a) shows the NMO MBJGGA bands with Γ₆ (s-type, red) above Γ₈ (p-type, blue) at Γ and a small gap; the number 27 meV is given in the text only. The statement is a reported calculation, and the paper itself shows (Fig. 6(b), 1% lattice reduction: 0.25 eV; Fig. S7: GGA zero-gap and inverted) that the result moves with the lattice parameter and functional. The lattice parameter used is the one from geometry optimisation, its value is not given, no experimental lattice parameter is reported to compare, and the treatment of the Dy 4f shell in the non-magnetic run is not stated (the bands of Fig. 6(a) show no 4f states near E_F, so they were presumably frozen in the core), so the numbers cannot be reproduced from the text (P-2, P-35). Convergence of an MBJ gap of 27 meV against k mesh and cutoff is not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The 27 meV MBJGGA gap is shown in Fig. 6(a) for the optimised lattice; it is not a robust property of the compound.

### F-02: The compound is a narrow-gap semiconductor (abstract)

**Internal evidence.** The abstract states a property of the compound. In the paper's own calculations: NM MBJGGA at the optimised lattice gives a 27 meV gap (F-01); GGA at the same lattice gives zero gap with an inverted band order and E_F at the Dirac point (Fig. S7(a)); FM MBJGGA+U gives a ≈ 15 meV gap with partly preserved inversion (Fig. 6(c)); a 1% smaller lattice parameter gives 0.25 eV (MBJGGA) or a trivial order (GGA) (Figs. 6(b), S7(b)). There is no measured gap: ρ(T) is not activated (B-01), σ1 shows a Drude term and no onset at 220 cm⁻¹ (27 meV) in the data, and carrier densities of 10¹⁸ cm⁻³ are measured. The main text (Sec. IV and V) states the functional dependence; the abstract states none.

**Literature.** Al-Sawai et al. (abstract read, C-011) relate the strength of the band inversion in half-Heuslers to the lattice parameter and the atomic charge, and report that, in the native state, compounds in the family can be nontrivial semimetals, nontrivial metals or trivial insulators; Feng et al. (abstract read, C-012) use MBJ for "accurate band inversion strength and band order" and discuss the difference from LDA. These support the sensitivity, not the specific result for DyPtSb.

**Strongest reading.** MBJGGA calculations at the optimised lattice parameter give a narrow-gap semiconductor (non-magnetic 27 meV, FM 15 meV); GGA gives an inverted zero-gap structure; no gap is measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Fig. S7, Sec. IV; C-011; C-012
- **Would settle it:** the calculation at the experimental lattice parameter, with convergence tests, and a measured gap (activation analysis or optical onset).
- **Summary:** The narrow-gap result depends on functional and lattice parameter in the paper's own figures; no gap is measured.

### F-03: Valence-band anisotropy and sensitivity to magnetic polarisation

**Check.** Fig. 6(c),(d) against 6(a),(b) shows changes of the band structure when the 4f moments are polarised (FM): splitting of the valence bands near Γ and a gap change from 27 to ≈ 15 meV. Fig. 7 shows differences between magnetisation along [001], [011] and [111] in a ± 0.15 eV window, with valence-band-maximum shifts of tens of meV. These are results of the FM calculation with the moments fixed to a direction; what is shown supports the abstract's wording as a statement about the calculation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 6 and Fig. 7 show band changes with polarisation and magnetisation direction of tens of meV in the FM calculation.

### F-04: Calculated anisotropy as an explanation of the AMR evolution

**Internal evidence.** The calculation is for a fully spin-polarised FM state with the moment along fixed directions (Fig. 7). The measurement is of an AFM state at 2 K and of partial polarisation at 4 T (M ≈ 4.8 µB, Fig. 1(c)) with the field rotated, which in a cubic crystal-field environment does not simply rotate the moment. No Fermi surface, conductivity tensor or AMR was calculated (p. 9: "beyond the scope of the present work"); the band shifts quoted are of order 0.03 eV, comparable with the energy scales (k_BT, Zeeman) of the experiment, with no estimate of their effect on ρ(θ). The calculation gives no quantity that can be compared with C₂ or C₄ or with the sign change of C₄. The text hedges ("possible explanation"), but ends the section with "the calculations provide a consistent framework for understanding the transport anisotropy and the field-dependent evolution observed experimentally", which does not carry the hedge. The paper's symmetry (D-01) and the C₂ result (D-04) are not addressed.

**Strongest reading.** Calculated band energies change by tens of meV with magnetisation direction in the FM state; their consequence for the AMR is untested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, Fig. 3, Fig. S4, p. 9
- **Would settle it:** a calculated ρ(θ) (Boltzmann transport on the FM bands for each direction) and comparison with C₂ and C₄, in the AFM or partially polarised state.
- **Summary:** A band shift of tens of meV in a fully polarised FM state is not connected to the measured AMR by any calculation.

### F-05: The calculated DOS is consistent with the optical conductivity

**Check.** Fig. 8 is the FM MBJGGA+U DOS, with a small DOS near E_F and broad Pt 5d / Dy 5d peaks near −1.5 eV and a Dy 4f peak above the conduction-band minimum; no σ1 is calculated, and the optical data are of the paramagnetic state (5 K, above T_N), not the FM state. The broad DOS peaks at ≈ −1.5 and +1 eV are of a spacing compatible with the 2.4 eV band of Fig. S6, which is a loose qualitative match for that band. The low-energy claim is less secure: the paper says (p. 9) that the very small DOS near E_F "reflects the nearly linear bands close to the Fermi level", and describes the conduction-band minimum as formed by "ideally linear bands" (p. 8), whereas it uses the lack of a linear σ1 to argue against Dirac-like bands. A small DOS near E_F is a property of linear bands as much as of a gapped semiconductor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, Fig. S6, pp. 8-9
- **Would settle it:** a calculated σ1(ω) for the NM or paramagnetic state compared with Fig. 4(b).
- **Summary:** No σ1 is calculated and the calculated DOS itself reflects linear bands near E_F.

### F-06: Trivial band order "similarly to the recent findings for LuPtSb [16]"

**Check.** Fig. 6(a) shows Γ₆ above Γ₈. Ref. [16] (Al-Sawai et al., PRB 82, 125208 (2010); the record matches) is 2010, not recent. Its abstract (C-011) lists LuPtSb among 28 compounds (M = Lu, La, Sc, Y with PtBi, AuPb, PdBi, PtSb, AuSn, NiBi, PdSb) and says that in native states some are trivial insulators, but it does not say which; the full text could not be opened (publisher paywall), so what [16] reports for LuPtSb is not verified.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-011
- **Would settle it:** the LuPtSb result in the full text of [16].
- **Summary:** Ref. [16] includes LuPtSb, but only its abstract could be read, which does not give the band order.

## Group F summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-01 (for E-05, F-02, G-04), F-03 and F-04 (for D-07, G-05)
- Registry changes made in this phase: none
