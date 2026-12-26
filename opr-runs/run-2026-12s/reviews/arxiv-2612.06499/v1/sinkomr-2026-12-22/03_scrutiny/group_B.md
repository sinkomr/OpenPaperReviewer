# Group B: Two states at D = 0

### B-01: Two metastable states

**Claim (verbatim).** "At zero Dzyaloshinskii–Moriya interaction (DMI), we find two metastable bubble states with nearly identical out-of-plane magnetization profiles." (Abstract)

**Internal evidence.** Two different seeds relax to two states (Figs. 1-3, Table II). The mz line scans agree (Fig. 3c, f); the type 2 outline is slightly non-circular (Fig. 1g-i). The energy check holds: with Nz = 0.881 for a 1000×1000×50 nm prism (Aharoni formula, my calculation), E_FM = (µ0Ms^2/2)Nz V - Ms B V = 4.88e-15 - 2.31e-15 = 2.57e-15 J, against 2.562e-15 J in Table II.

**Literature.** Type 1 and type 2 bubbles are long known (general background; no source opened for it). Micromagnetics of point singularities depends on mesh size and needs extrapolation to zero cell size [C-006].

**Alternatives.** (1) The type 2 state could be held by the 5 nm layering. Its Q is ≈1 in the outer layers and ≈0 inside (Fig. 2). In a continuous field Q can change between planes only through singular points (Bloch points), here between about z = 2.5-7.5 and 42.5-47.5 nm. The paper does not mention them or refine the mesh. (2) The state could be a symmetric stationary point reached from a symmetric seed, not a minimum. No perturbed restart is reported.

**Standard practice.** Mesh refinement for states with singularities (P-9), and a stability test (P-10). Neither is reported.

**Strongest reading.** Energy minimization on a 1×1×5 nm mesh, from two seeds, yields two distinct states of similar size. Type 1 is unlikely to be in doubt; the local stability and mesh independence of type 2 are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Sec. II B-C; C-006
- **Would settle it:** relax the type 2 state with dz = 2.5 and 1.25 nm after a small random perturbation.
- **Summary:** Two relaxed states are shown, but the type 2 state's mesh independence and local stability are untested.

### B-02: Type 1 charge

**Check.** Fig. 2 shows Q ≈ 1 (±0.02) in all ten layers, and Fig. 1(d-f) a continuous winding. The sign is fixed by the convention in Eq. (4).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Layer charge is unity throughout.

### B-03: Type 2 suppresses Q inside

**Claim (verbatim).** "The other is a type 2 bubble whose Bloch-line-like defects suppress Q in the film interior." (Abstract)

**Internal evidence.** Fig. 2 gives Q ≈ 0 in the eight inner layers; Fig. 1(k) shows two line defects in the central layer. The wall halves both point along +y (Fig. 3e), so their windings cancel. The outer layers keep Q ≈ 1, as the text states.

**Literature.** Consistent with the two-Bloch-line bubble as the paper's introduction describes it; no outside source was opened for this.

**Alternatives.** Mesh pinning, treated under B-01, is not counted again here.

**Strongest reading.** As written, for the state obtained on this mesh.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(j-l), 2
- **Summary:** The relaxed type 2 state has Q ≈ 0 in the interior.

### B-04: Energies

**Check.** Table II differences reproduce (2.55e-19 and 3.737e-18 J). The type 1 excess is about 1e-4 of the total energy; no stopping criterion is given (P-2), but the ordering is large.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Table and text agree.

### B-05: Type 1 favoured

**Check.** Type 2 lies 3.5e-18 J above type 1, about 2800 kT at 90 K (kT = 1.24e-21 J).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from Table II.

### B-06: Energy ordering and metastability

**Claim (verbatim).** "This comparison establishes their metastability under the present conditions but does not address their experimental nucleation pathway." (Sec. III A)

**Internal evidence.** The comparison is of total energies of three relaxed configurations. A higher energy than the uniform state says that a state is not the ground state; it says nothing about whether it is a local minimum. The persistence under minimization, mentioned just before, is the only stability evidence.

**Alternatives.** A saddle point or a mesh-pinned state would give the same table.

**Standard practice.** Perturbation and relaxation, a barrier calculation or an eigenmode analysis (P-10).

**Strongest reading.** Both states survive minimization and lie above the uniform state.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table II, Sec. III A
- **Would settle it:** perturbed restarts or an energy-barrier calculation.
- **Summary:** An energy ordering cannot establish that a state is a local minimum.

### B-07: Sign of my

**Check.** Fig. 3(b, e) show the stated signs. It holds for this orientation of the type 2 wall; rotating the Bloch-line axis would change which component shows it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 3.

## Group B summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
