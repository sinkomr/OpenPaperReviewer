# Phase 3: Group C: Circular dichroism and topological interpretation

### C-01: Dichroism reverses with k

**Check.** Fig. 3c,d show the sign change at 70 and 60 eV. It occurs for the marked band and also across bulk-assigned bands and most of the image; some inner features at 60 eV behave differently. Normalisation and incidence geometry are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d
- **Summary:** The difference maps change sign between negative and positive kx.

### C-02: Spin-momentum locking and topology

**Claim (verbatim).** "indicating spin–momentum locking and the topological nature of these surface states." (Abstract)

**Internal evidence.** The antisymmetry fills almost the whole map, including inner bulk-like bands (Fig. 3c,d), which in a centrosymmetric crystal are spin degenerate. No spin-resolved data, no incidence geometry, no non-topological reference band.

**Literature.** Scholz et al. found that dichroism from topological surface states changes sign several times with photon energy and assigned it to a final-state effect [C-007]. The paper cites [56]-[58] for helicity coupling to spin; those were not opened for this review.

**Alternatives.** Experimental handedness (mirror geometry of light, sample and analyser); orbital angular momentum; final-state interference.

**Standard practice.** Spin-resolved ARPES, many photon energies, azimuthal rotation (P-13). Even a measured spin texture would not by itself show topological protection (B and A-06).

**Strongest reading.** Circular dichroism is antisymmetric in kx at two photon energies.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d; C-007
- **Would settle it:** Spin-resolved ARPES on the marked band.
- **Summary:** A left-right dichroism sign change occurs for bulk bands too and cannot separate spin texture from geometry or final-state effects.

### C-03: Topological surface states from weak topology

**Claim (verbatim).** "These surface states are open parallel to L̄ − Ȳ that arise from weak topological symmetry protection." (Conclusions; also Abstract and Sec. IV)

**Internal evidence.** The paper gives (ν0;ν1ν2ν3) = (0;111) and states that the measured face is primitive (11̄1̄). Since (1,−1,−1) ≡ (1,1,1) mod 2, the face normal is parallel to Gν = Σνi bi.

**Literature.** Fu and Kane: for surfaces G = Gν mod 2 there are no topologically protected surface states [C-002]; see also [C-003]. Recomputed from Xu et al. Table II (XSb2, Π21) [C-001]: δ = (Γ,N,N′,Y,Z,M,M′,L) = (−,+,+,+,−,−,−,+). For G ≡ (111) the pairs Γ–L, N–M′, N′–M, Y–Z all give π = −1. All four surface parities are equal, so no protected crossing. The same table gives protected states on (001). The TCI phase protects (010) only [C-012]. Lee et al. and Roy et al. mention weak-TI surface states on this kind of face [C-004, C-006] without this parity evaluation.

**Alternatives.** Trivial, Rashba-like or dangling-bond surface states, which can also be open and spin-textured.

**Standard practice.** A surface-parity analysis for the measured face (P-11).

**Strongest reading.** Surface states may exist on this face; weak-topology protection does not apply to them.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. I indices (0;111), Fig. 1b caption; C-001; C-002; C-003
- **Would settle it:** Recompute δi with the authors' own wave functions for primitive (11̄1̄); a different result would have to change the stated indices.
- **Summary:** With the stated indices (0;111), (20-1) = primitive (1,-1,-1) is the face on which weak topology protects no surface state.

### C-04: Distinct surface states on two lines are topological

**Claim (verbatim).** "Distinct topological surface states appear along L̄ − X̄ and Ȳ − X̄ 1 ." (Conclusions)

**Internal evidence.** Blue arrows in Fig. 2b mark the bands.

**Literature.** Surface states on this plane were reported before [C-004]. The parity result of C-03 applies [C-001, C-002].

**Alternatives.** Trivial surface states.

**Standard practice.** Surface weight and parity analysis (P-11).

**Strongest reading.** Bands assigned as surface states appear along L̄–X̄ and Ȳ–X̄1.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Fig. 2b; C-001; C-002
- **Would settle it:** Surface-weight calculation plus parity analysis.
- **Summary:** Surface-like bands along these cuts are plausible; calling them topological is contradicted by the face-parity analysis (C-03).

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
