# Group E: Pairing symmetry and superconducting topology

### E-01: No TRSB in strong SOC

**Check.** Follows from 1D irreps. Stated for D2h in [C-002] and [C-003].

**Strongest reading.** As written, for a single instability.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002; C-003
- **Summary:** Standard result: D2h with strong SOC admits no TRS-breaking state at a single transition.

### E-02: Weak-SOC states have point nodes

**Claim (verbatim).** "however, all such states possess point nodes [15, 65], inconsistent with the experimentally observed fully gapped superconductivity" (p.4)

**Internal evidence.** Premise of the elimination.

**Literature.** The TRS-breaking states in [C-002] (Table I) are d = (1,i,0)X(k) with X = XYZ, Z, Y or X, which vanish on planes, giving line nodes on a Fermi surface; [C-003] states 'the line nodes implied by the earlier symmetry analyses'. [C-004] calls them nodal.

**Strongest reading.** All those states are nodal, so the elimination by a full gap would still work; the description is wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003; C-004
- **Would settle it:** Replace 'point nodes' with the nodal structure of each state.
- **Summary:** The cited classification gives line-nodal basis functions; [C-003] calls them line nodes.

### E-03: Nonsymmorphicity cannot give TRSB

**Check.** Group-theoretic; ref. [66] was not opened.

**Strongest reading.** As written for a uniform order parameter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.4; C-002
- **Summary:** At zero pair momentum the irreps are those of the point group, all one-dimensional.

### E-04: INT most probable

**Claim (verbatim).** "indicates an internally antisymmetric nonunitary triplet (INT) state as the most probable superconducting ground state" (Abstract)

**Internal evidence.** p.4 rejects all TRS-breaking single-band states: strong-SOC D2h has none (E-01), and the weak-SOC ones are nodal and 'strong SOC effects' rule them out. It then proposes INT with a free complex d-vector η = (1, e^{iπ/4}, 0)/√2, which needs spin rotation to be nearly free. The paper's own DFT gives SOC splitting up to ~80 meV, far above a sub-meV gap scale.

**Literature.** INT was proposed for LaNiGa2 explicitly in the weak-SOC D2h⊗SO(3) setting [C-003, C-004]; with strong SOC the components of d belong to different irreps and do not condense together [C-002].

**Alternatives.** Conventional s-wave with an extrinsic origin of the ZF signal; a split transition; loop-current or other states. No calculation compares energies. The phase π/4 is chosen without justification.

**Standard practice.** P-14.

**Strongest reading.** If TRS is broken (C-05 unproven) and the relevant bands have effectively weak SOC, INT is a symmetry-allowed nodeless candidate. 'Most probable' is not shown for a strong-SOC material.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.4–5; C-002; C-003; C-004
- **Would settle it:** An SOC-inclusive gap calculation for YbSb2, showing a TRS-breaking INT solution with a single transition.
- **Summary:** INT is a weak-SOC construction, but the paper uses strong SOC to reject the other weak-SOC states.

### E-05: INT model is fully gapped

**Claim (verbatim).** "built on the normal-state Hamiltonian in Eq. (2), exhibits a full gap consistent with experimental observations in YbSb2" (p.5)

**Internal evidence.** Referenced to SM; Fig. 3 shows only a surface spectral function in a small window.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5
- **Would settle it:** Supply the QPDOS figure.
- **Summary:** The quasiparticle density of states is only in the missing supplement.

### E-06: Parallel sheets favour INT

**Claim (verbatim).** "The presence of parallel and nearly degenerate Fermi surface sheets in YbSb2 provides favorable conditions to stabilize the INT state." (p.5)

**Internal evidence.** Asserted. Near-degenerate sheets were argued to help in LaNiGa2 [C-004], and [C-003] builds an ab initio pairing model for that compound, not this one.

**Strongest reading.** A qualitative motivation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5; C-003
- **Would settle it:** An energetics comparison for YbSb2.
- **Summary:** No pairing calculation shows that these sheets favour INT.

### E-07: Model has Majorana surface modes

**Claim (verbatim).** "this INT state hosts gapless Majorana surface modes" (Abstract)

**Internal evidence.** Fig. 3 uses a cubic two-orbital Dirac model (b = 0.5, v = 1, m = −0.7, µ = 0.9 or 1.2, Δ0 = 0.1) that is not fitted to the DFT bands of orthorhombic YbSb2. It shows zero-energy states along (kx, 0) for both µ.

**Literature.** The paper's state breaks TRS and spin rotation, which puts the BdG Hamiltonian in class D; class D in three dimensions has no strong invariant [C-005, Table I]. Surface zero modes can still be protected by weak or crystalline invariants, which the paper does not identify. Hsieh–Fu-type states [76] rely on a TRS-invariant (class DIII) setting.

**Alternatives.** Accidental or model-symmetry crossings.

**Standard practice.** P-15.

**Strongest reading.** In the chosen model the INT pairing gives zero-energy surface states. Whether they are gapless over the zone, protected, or present in YbSb2 is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-005
- **Would settle it:** Surface spectra over the full surface zone for a YbSb2-based Hamiltonian, with the protecting symmetry and invariant stated.
- **Summary:** A toy model shows zero-energy surface states on one momentum line; this is not a demonstration for YbSb2 and no invariant is given.

### E-08: Linear Majorana mode at Γ

**Claim (verbatim).** "A linearly dispersed Majorana mode appears at the Γ point, characteristic of a three-dimensional topological superconductor." (p.5, Fig. 3)

**Internal evidence.** In Fig. 3(a), enlarged, the two branches are flat and tangent at kx = 0 over |kx/π| ≲ 0.05; only Fig. 3(b) (µ = 1.2) has a linear crossing.

**Literature.** 'Three-dimensional topological superconductor' has no strong class-D meaning [C-005].

**Strongest reading.** A linear crossing at µ = 1.2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(a); C-005
- **Would settle it:** Give the low-k dispersion for both µ.
- **Summary:** At µ = 0.9 the branches touch flatly at Γ, not linearly.

### E-09: µ drives topological transition

**Claim (verbatim).** "As the chemical potential increases, this secondary crossing gradually opens up, signaling a topological phase transition driven by tuning of the chemical potential" (p.5)

**Internal evidence.** A transition needs the bulk (or protecting-symmetry) gap to close; none is shown. The text says the secondary crossing 'gradually opens up' from two values, and the Fig. 3 caption says the additional crossing 'becomes more prominent with increasing µ', the opposite of panel (b), where it is gone.

**Strongest reading.** The surface dispersion differs between the two µ.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** Scan µ, showing the bulk gap and an invariant.
- **Summary:** Two values of µ and no bulk gap closing do not show a topological phase transition.

### E-10: YbSb2 is a topological superconductor

**Claim (verbatim).** "establishing YbSb2 as a topological superconductor" (Abstract)

**Internal evidence.** The chain is: TRS broken (C-05, unproven) → INT (E-04, not shown compatible with SOC) → surface states of a cubic model (E-07). No surface or spectroscopic measurement is made. The summary itself defers ARPES and STM to future work and calls the state 'most plausible'.

**Literature.** A TRS-broken 3D superconductor is in class D, which has no 3D strong topological phase [C-005]; the normal-state Z2 index does not carry over by itself.

**Alternatives.** Conventional s-wave pairing on a Z2 metal, which could give surface superconductivity of a different character and is not excluded.

**Standard practice.** P-6, P-15.

**Authors' best reply.** A Z2 metal with surface states at EF could host surface topological superconductivity even with conventional pairing, and p.1 and p.5 use 'suggest', 'propose' and 'most plausible'. The paper does not argue the first route or test it, and its abstract states the result as established. A possibility that the material is a topological superconductor is the unproven claim itself, not a narrower established one.

**Strongest reading.** YbSb2 has a computed nontrivial normal-state Z2 index and is a system in which topological superconductivity could be sought. The evidence does not make it a topological superconductor, even in the material-level weaker form 'demonstrated candidate state with surface modes'.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3, p.4–5; C-005
- **Would settle it:** Phase-sensitive or surface spectroscopy (STM/point contact) on YbSb2, and an invariant computed for a Hamiltonian fitted to its bands with an experimentally supported order parameter.
- **Summary:** Neither the order parameter nor a topological invariant is established, and the surface calculation is a toy model.

### E-11: Type-I, triplet and topology coexist

**Claim (verbatim).** "type-I superconductivity coexists with triplet-pairing and nontrivial topology" (Abstract)

**Internal evidence.** Type-I: D-01. Normal-state topology: B-02, B-04. Triplet pairing: rests on C-05 and E-04.

**Literature.** Type-I [C-001] and a nodal line [C-006] were reported separately; [C-006] already noted their coexistence.

**Strongest reading.** Type-I superconductivity coexists with a computed nontrivial normal-state band topology.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; C-001; C-006
- **Would settle it:** Evidence for the pairing symmetry (see E-04).
- **Summary:** Type-I and normal-state topology coexist; triplet pairing is not shown.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 3 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
