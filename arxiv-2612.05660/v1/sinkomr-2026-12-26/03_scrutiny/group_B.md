# Phase 3: Group B, tight-binding model

### B-01: Spin-orbit and Zeeman after rotation

**Check.** Rotating s_y to the quantization axis turns i nu s_y into an intrinsic spin-orbit term and leaves a transverse Zeeman term s_x, which does not commute with it. Both spin conservation and the fermionic time reversal i s_y K are broken. Spinless time reversal K (all hoppings are real) remains; see B-09.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from Eq. (1).

### B-02: Spin-degenerate valleys at theta = 0

**Claim (verbatim).** "The SU(2) gauge field progressively separates the spin-degenerate valleys [Fig. 1(a)] into spin-polarized ones at distinct momenta" (p.3)

**Internal evidence.** Fig. 1(a) and the left side of Fig. 2(b) are schematics. I diagonalized Eq. (1) at theta = 0 with the stated t0 = -1, t0' = -0.7, t1 = -0.3 (model and code in 05_methods.md). At the zeros of the nearest-neighbour structure factor the levels are E = -0.3, -0.3, +0.3, +0.3, but these are not the band edges. The band edges lie nearby at E = -0.119 and +0.119, where the next levels are at -0.603 and +0.603: a splitting of 0.48 |t0|. The bulk gap at theta = 0 is 0.24 |t0|, at theta = pi/2 it is 0.40 |t0|, the latter matching Fig. 2(c).

**Literature.** [C-006] concerns flux moving Dirac points in a model without this second-neighbour term; it does not address the degeneracy here.

**Alternatives.** As written, the s_x term is a field t1 cos(k.a2) s_x, the same on both sublattices (it depends on momentum), so it splits spin at theta = 0. A degenerate spectrum would result if s_x changed sign between sublattices, but Eq. (1) and Fig. 2(a) give no such sign, and that variant gives a 0.36 |t0| gap at theta = pi/2, not the 0.40 |t0| of Fig. 2(c).

**Standard practice.** A schematic of the mechanism should follow from the model with the stated parameters (P-6).

**Strongest reading.** Increasing theta changes the valley positions and takes the zigzag edge spectrum from gapped to gapless (B-08). The starting valleys are already spin-split.

**Severity.** The gapless spectrum at theta = pi/2 is computed directly from Eq. (1) (Fig. 2(e), p.5) and does not use degeneracy at theta = 0, so once the description of the starting point is corrected the conclusions stand.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1), p.3; Fig. 1(a); Fig. 2(a),(c)
- **Would settle it:** The theta = 0 bulk bands of Eq. (1) plotted with spin character (Supplemental S2 may contain them).
- **Summary:** At theta = 0 the model's band-edge states are not spin-degenerate.

### B-03: Four valleys

**Check.** At theta = pi/2, Fig. 2(c),(d) show four extrema at distinct momenta with Berry curvature; my diagonalization reproduces the 0.40 |t0| gap. Flux moving Dirac points on this lattice is consistent with [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Model output, reproduced.

### B-04: Valleys spin-polarized

**Check.** Fig. 2(c) shows near-saturated colours at the four valley extrema although s_x mixes spin.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Read from Fig. 2(c); not recomputed valley by valley.

### B-05: Spin-Chern number 2

**Check.** I computed projected spin Chern numbers on a 60 x 60 grid: C+ = -1, C- = +1, projected-spin gap at least 1.2, at theta = 0, 0.125, 0.25 and 0.5 pi. So |C+ - C-| = 2, the convention of [C-003]; with Cs = (C+ - C-)/2 it would be 1. The paper should state the convention. The number is the same at theta = 0, so theta does not create the topology.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced, in the C+ minus C- convention.

### B-06: Existence of helical edge states

**Check.** A nonzero spin Chern number with open spin and bulk gaps is associated with a pair of counter-propagating boundary modes, seen in Fig. 2(e),(f) and in my ribbon. It does not make them gapless [C-001, C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Existence, not gaplessness, follows.

### B-07: Branches separated in momentum

**Check.** Fig. 2(e) shows the two branches on one edge in disjoint kx ranges; my zigzag ribbon agrees. Fig. 2(f) was read, not recomputed; its caption omits (f) from the parameter list.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Direct model output.

### B-08: Theta drives gapped to gapless

**Claim (verbatim).** "With increasing the phase of the SU(2) gauge field, spin-polarized valleys progressively separate, driving the transition from gapped to gapless helical edge states." (Abstract)

**Internal evidence.** The main text shows edge spectra only at theta = pi/2; Fig. 1 is a schematic. In my zigzag ribbon the widest energy interval inside the bulk gap without a state on one edge is 0.17 of 0.24 |t0| at theta = 0, 0.14 of 0.40 at theta = pi/4 (counting every state with more than half its weight on that half of the ribbon) and 0.0005 of 0.40 at theta = pi/2.

**Literature.** Consistent with [C-002] on momentum separation.

**Alternatives.** The transition depends on edge termination: a bearded edge of the same model is not gapless at theta = pi/2 (B-09). For the unmodified zigzag edge it holds.

**Standard practice.** A sweep in theta should be shown (P-3, P-8); it may be in Supplemental S2.

**Strongest reading.** For the clean zigzag edge at these parameters, the edge spectrum is gapped at theta = 0 and pi/4 and gapless at pi/2.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 2; reviewer calculation
- **Summary:** Reproduced for the clean zigzag edge; the paper shows only the endpoint.

### B-09: Robustly gapless without symmetry protection

**Claim (verbatim).** "Owing to such spectral isolation, the two spin edge channels are fully decoupled, and the helical edge states remain robustly gapless even without symmetry protection." (p.5)

**Internal evidence.** Fig. 2(e),(f) show clean ribbons only. In the same model I added an on-site potential V on the outermost zigzag row (translation preserved). Widest interval without an edge state, out of a 0.40 |t0| bulk gap, for V on both layers: |V| = 0.5: 0.002; 1.0: 0.012; 1.5: 0.091; 2: 0.154; 4: 0.180. A potential on one layer only gives 0.074 at |V| = 1.5 and 0.131 at 2 on one layer, and 0.004 and 0.019 on the other. So a strong enough edge perturbation opens an edge gap. Termination matters even without a potential: removing the outermost site (a bearded edge) leaves an edge band within |E| < 0.06 that does not reach the bulk bands, with no edge state from there to the bulk gap edges at 0.20 (interval 0.14).

**Literature.** [C-002] states that translation symmetry is required. [C-001] states that gaplessness depends on boundary microstructure. [C-004] found a small edge gap in a time-reversal-broken quantum spin Hall ribbon with nonzero spin Chern numbers.

**Alternatives.** Besides edge potentials, disorder breaks translation and couples the two momentum ranges (D-05, E-05). The real hoppings give spinless time reversal, which makes the two branches mirror images in kx but, squaring to +1, does not forbid a gap.

**Standard practice.** A protection claim states which perturbations it covers and tests edge terminations (P-8, P-9).

**Strongest reading.** Gapless for the clean zigzag edge (and the armchair edge of Fig. 2(f), not recomputed), and in the model for zigzag edge potentials up to about |t0|; no Kramers degeneracy is needed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(e); C-002; C-001; reviewer calculation
- **Would settle it:** Edge spectra for other terminations and for strong edge potentials of both signs.
- **Summary:** Gapless only for some boundaries: in the model a bearded edge is not gapless, and a strong zigzag edge potential opens a gap.

### B-10: Symmetry-free new class

**Claim (verbatim).** "These results reveal a class of gapless helical edge states that are symmetry-free, fundamentally distinct from previously known helical edge states." (p.5)

**Internal evidence.** The evidence is Fig. 2. No comparison with earlier spin-Chern or type-II edge states is made.

**Literature.** [C-002] describes momentum-separated opposite-spin edge states requiring only translation symmetry, which is the same structure. [C-001] reports spin-Chern boundary states without symmetry constraints.

**Alternatives.** The states may belong to the known momentum-separated family. Nothing shown distinguishes them.

**Standard practice.** A claim of a new class needs a distinguishing invariant or behaviour (P-5).

**Strongest reading.** Edge states that are gapless without Kramers protection, in a new lattice model; translation symmetry along the edge is still used.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.5; C-002; C-001
- **Would settle it:** An observable or invariant that separates these states from those of [57] and [34].
- **Summary:** Neither symmetry-free (translation is needed) nor shown to be a distinct class.

## Group B summary

- Verdicts: 7 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-07, B-09
- Registry changes made in this phase: none
