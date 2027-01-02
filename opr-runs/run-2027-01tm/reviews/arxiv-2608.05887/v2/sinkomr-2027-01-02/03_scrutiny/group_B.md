# Phase 3: Group B, First-principles electronic structure and topology

### B-01: Gap between nonbonding and antibonding 3d states

**Check.** Fig. 2d–e support the orbital characters. At the resolution of the plot the PBE conduction minimum and valence maximum both reach E_F, so the calculation does not itself show a gap, and the 'flat' dxz/dyz bands span several tenths of an eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, 2g
- **Would settle it:** State the PBE gap and show the bulk bands near E_F enlarged.
- **Summary:** Orbital characters are as shown, but the plotted PBE bands show essentially no indirect gap and the dxz/dyz bands disperse by several tenths of eV.

### B-02: Slab calculation gives surface bands in the gap

**Check.** Fig. 2g shows surface-weighted branches crossing E_F. The ARPES data are on (010), not (101) [C-010], so 'consistent' is qualitative.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g
- **Summary:** The plotted slab bands show surface-weighted branches crossing E_F; the ARPES comparison is qualitative and on a different face.

### B-03: Surface states decay within a few layers

**Check.** Fig. 2h shows this for the Γ point.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h
- **Summary:** Fig. 2h shows the Γ-point wavefunction concentrated in the top layers and extending above them.

### B-04: Wannier centres in interatomic region

**Check.** Fig. 2i shows two WCCs on the atom-free plane at 0.5 (others cluster near atoms). Ref. [30] lists FeSb2 (ICSD 42604) with obstructed Wyckoff sites and (101) among cleavage planes with surface states [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2i
- **Summary:** Fig. 2i shows two centres on the plane midway between Fe layers, matching the obstructed-site entry for FeSb2 in ref. [30].

### B-05: Bulk topological polarization

**Claim (verbatim).** "resulting in a topological polarization of the bulk." (Sec. III A, p. 3; also Intro: 'First-principles calculations identify a topological polarization')

**Internal evidence.** No Zak phase or polarization value is printed. Fig. 2i, enlarged, allows it to be computed. Per period there are 18 bands: 16 in ± pairs about the Fe plane (x and −x, as inversion requires) and 2 at 0.5, coincident along Γ̄–X̄–S̄ and split along S̄–Ȳ–Γ̄. Eq. (1) is their sum mod 2π: θ/2π = Σx = 8×0 + 2×0.5 = 1 ≡ 0. Moving the origin to the other inversion plane shifts θ by 18π ≡ 0. The Wannier analysis is without SOC (Sec. V H), so each line is a spin-degenerate band; spin doubles the charge and cannot make zero nonzero. The paper's definition (Sec. II) is 'symmetry-quantized bulk polarization characterized by the Zak phase', quantized value π.

**Literature.** Ref. [30] classifies FeSb2 as an obstructed atomic insulator [C-001]: Wannier centres on empty sites. That allows surface states when a cleavage plane cuts them, without requiring a net dipole. Two centres per surface cell is what the two 2b sites on that plane give.

**Alternatives.** The surface bands of Fig. 2g are explained by cutting the two obstructed (bonding) Wannier centres, i.e. dangling-bond-type states. Nothing in the paper requires a π Zak phase for them [C-002].

**Standard practice.** P-8: the quantized value is the defining result and is not reported.

**Strongest reply.** The two interatomic centres each sit at π, and Sec. II says the Wilson loop resolves the individual hybrid centres that 'contribute' to the Zak phase. It does not answer: Eq. (1) and the paper's definition sum over all occupied bands; the two bands meet at Γ̄ and on Γ̄–X̄–S̄, so neither has its own invariant; their π values add to 2π.

**Strongest reading.** The bulk has Wannier charge at interatomic positions and a (101) cut through it, giving surface states in DFT.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2i, Eq. (1), Sec. II definition; C-001, C-002
- **Would settle it:** Report θ(k∥) of Eq. (1) summed over all occupied bands for the (101) normal, with the band list.
- **Summary:** Fig. 2i has two Wannier centres at 0.5 and the rest in ± pairs, so the Zak phase of Eq. (1) is 2π ≡ 0 at every k∥: no topological polarization.

### B-06: Surface states of topological-polarization origin

**Claim (verbatim).** "We therefore assign these surface states of FeSb2 to polar surface states of topological-polarization origin." (Sec. III A; Abstract; Sec. IV)

**Internal evidence.** The assignment rests entirely on B-05. The slab bands (B-02) and interatomic WCCs (B-04) stand.

**Literature.** Obstructed surface states for FeSb2 (101) were already catalogued [C-001]. Ref. [22] holds that surface states are not tied to the Zak phase [C-002].

**Alternatives.** Ordinary cut-bond surface states from two Wannier centres per cell; band bending at an interface. Neither is excluded, and the first is what Fig. 2i indicates.

**Standard practice.** Compare terminations, and show that the states disappear for a cut that crosses no Wannier centre.

**Strongest reply.** Sec. II says the Zak-phase and obstructed-atomic-insulator pictures share one real-space description, so these are the same states. The shared part (off-atom Wannier centres, surface states) stands as B-02 and B-04. The attribution judged here does not: an obstructed atomic insulator need carry no polarization or nontrivial topology. A reader who takes the two names as one claim would rate this Partially Supported, Major.

**Strongest reading.** DFT predicts (101) surface states associated with two obstructed Wannier centres, as expected for a catalogued obstructed atomic insulator. The term 'topological polarization' is not established for FeSb2.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: Fig. 2i; C-001, C-002
- **Would settle it:** A computed nonzero Zak phase, or restating the origin as obstructed-atomic-insulator surface states.
- **Summary:** The assigned origin needs a nonzero Zak phase, which the paper's own Fig. 2i excludes; an obstructed-site origin remains possible but is a different statement.

### B-07: Narrow surface band, 200 meV

**Check.** Read from the enlarged Fig. 2g (±0.02 eV): surface-weighted branches in the gap run from about −0.17 to +0.2 eV; each spans about 0.3 eV. Along X̄–S̄ they move 0.06–0.07 eV. They are narrower than the dispersive bulk band, but not 200 meV overall.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2g
- **Would settle it:** Give the width of each branch and of the X–S segment.
- **Summary:** Read from Fig. 2g, the surface branches span about 0.35–0.4 eV overall (about 0.3 eV each); X–S disperses by some 60 meV.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-06
- Registry changes made in this phase: none
