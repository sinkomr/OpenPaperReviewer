# Group D: Pairing symmetry theory

### D-01: Band structure background

**Check.** Jiang et al. find one 3D and two quasi-1D Cr-3d sheets [C-011]; Watson et al. resolve only the 1D ones [C-012].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ref. [31] states this.

### D-02: ASOC size

**Claim (verbatim).** "there may well exist an ASOC, although smaller than 20 meV, but still noticeably larger than the superconducting gap of only about 1 meV [36]." (p. 4)

**Internal evidence.** An upper bound from ARPES and a calculated 60 meV are offered; nothing bounds the splitting from below.

**Literature.** Jiang et al.: about 60 meV on the 3D and one quasi-1D sheet [C-011]. Watson et al.: resolution 23 meV, splitting not resolved [C-012].

**Alternatives.** Splitting could be strongly momentum dependent or very small on the pairing sheet.

**Standard practice.** A measured or computed splitting per sheet and component. (P-6)

**Strongest reading.** A finite ASOC is expected by symmetry, with magnitude below roughly 20 meV on the observed sheets.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-011; C-012
- **Would settle it:** Higher-resolution ARPES or quantum oscillations giving the splitting.
- **Summary:** The upper bound is measured; the lower bound is a plausibility argument.

### D-03: Form of the ASOC

**Claim (verbatim).** "Under the D3h symmetry, it acquires the following general form," (p. 4, Eq. (3); SM Eq. (S2))

**Internal evidence.** Eq. (3) prints λ2[(kx²−ky²)kz sy − 2kxky kz sx]. Written as Im[(kx − i ky)² (sx + i sy)] kz, it changes phase under a 120° rotation. The invariant partner is (kx²−ky²)sy + 2kxky sx. I checked numerically: with the printed sign the lattice form (S4) violates C3 by up to order unity; with the sign flipped the mismatch is at machine precision. The λ1 term is invariant.

**Literature.** None needed; this follows from the D3h symmetry the paper states.

**Alternatives.** A different axis convention does not repair it: the λ1 term and Table 1 fix the convention used.

**Standard practice.** Symmetry check of every term (P-14). (P-8, P-14)

**Strongest reading.** For d = kz ẑ the spectrum depends only on the λ1 term and the magnitude of the in-plane term, so Fig. 3 and the A″1 kz ẑ results are unaffected. For in-plane d-vectors the node positions change. By my analytic check of d·g, the time-reversal-invariant states remain nodal with the corrected sign.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (3), (S2), (S4)
- **Would settle it:** Recompute Table 1 with the invariant form.
- **Summary:** The printed in-plane term is not invariant under the threefold rotation.

### D-04: Without ASOC: two pz states can be fully gapped

**Check.** |d| is proportional to |kz| and finite on quasi-1D sheets near kz = ±π/2; for E′ only for the real combinations, as the text says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from sheets that do not cross kz = 0.

### D-05: ASOC couples equivalent gap functions

**Check.** Basis functions of one irrep are generically mixed by a symmetry-allowed spin-orbit term. The printed sign (D-03) must be corrected for this to hold as argued.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from symmetry for an invariant ASOC.

### D-06: With large ASOC no triplet state is nodeless

**Claim (verbatim).** "Our analysis reveals that none of the spin-triplet pairing states sustain a nodeless pairing, highlighting the ASOC-induced significant modifications to the gap structure." (p. 4)

**Internal evidence.** Table 1, λ1 = λ2 = 5Δ. The computation used the non-invariant term (D-03).

**Literature.** No outside source.

**Alternatives.** With the invariant sign, d·g for the in-plane and mixed real states still changes sign on planes through the Fermi sheets (for example kz ky(3kx²−ky²) for kx x̂ + ky ŷ), so nodes remain.

**Standard practice.** Recompute the table; the letters for chiral states were not rechecked in detail. (P-14)

**Strongest reading.** The claim as written, for the single-orbital model and these amplitudes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Survives the sign correction on an analytic check of the real states.

### D-07: Full gap for negligible in-plane ASOC

**Check.** At λ2 = 0, d ∥ g and the gap is Δ|sin kz|; Fig. 3a shows it closed by λ2 = Δ, consistent with the size of the lattice harmonics.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from d parallel to the spin-orbit vector.

### D-08: Susceptibility anisotropy matches Knight shift

**Claim (verbatim).** "The resultant state can also produce distinctive spin susceptibility anisotropy that is consistent with a recent NMR Knight shift measurement." (abstract)

**Internal evidence.** Fig. 3b, λ2 = 0: χzz follows the Yosida function to zero and χxx stays at 1. 'Resultant state' is the highly anisotropic case.

**Literature.** Yang et al. report the same behaviour of the Knight shift [C-004].

**Alternatives.** Any triplet state with d ∥ c gives this, including E′ (px ± ipy)ẑ, which [19] itself proposed with point nodes; the match does not select A″1.

**Standard practice.** Appropriate as a consistency statement. (P-6)

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** At λ2 near zero χzz vanishes and χxx is unchanged, as measured.

### D-09: Agreement persists for larger λ2

**Claim (verbatim).** "The agreement persists up to a λ2 larger than ∆ but still noticeably smaller than λ1 . However, the superconducting gap is already closed at λ2 ≃ ∆, as shown in Fig. 3 (a)." (p. 4)

**Internal evidence.** Fig. 3b: χzz(0) ≈ 0.30 at λ2 = 2Δ and 0.55 at 5Δ.

**Literature.** The measured c-axis shift 'vanishes toward zero temperature' [C-004].

**Alternatives.** Orbital and background contributions make quantitative comparison uncertain, which supports only a qualitative statement.

**Standard practice.** State a tolerance from the data. (P-8)

**Strongest reading.** Qualitative anisotropy persists; quantitative agreement is best for λ2 ≪ Δ, which is also the only fully gapped case.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-004
- **Would settle it:** Comparison of the computed curves with the measured spin shift and its errors.
- **Summary:** At λ2 = 2Δ χzz saturates near 0.3, not zero.

### D-10: s-wave conflicts with Knight shift

**Check.** SM Fig. 5 shows χxx falling to about 0.6-0.7, against an unchanged in-plane shift [C-004]. With ASOC far larger than Δ the drop depends on geometry and Van Vleck-like terms; only λ1 = 5Δ is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown for the chosen λ1 = 5Δ.

### D-11: 3D bands: one fragile option

**Check.** Table 1 lists F without ASOC only for the mixed A″1 state on the 3D sheet and L with it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches Table 1; survives the sign check.

### D-12: Sign change and missing coherence peak

**Check.** The gap kz changes sign between sheets; the absence of the peak is reported [C-007, C-008]. It is a consistency argument, not a discriminator.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A sign-changing gap suppresses the coherence peak.

### D-13: Proposed pairing: triplet A1''

**Claim (verbatim).** "we propose that the superconductivity in K2 Cr3 As3 is likely primarily of spin-triplet nature and belongs to the A′′1 irreducible representation (irrep) of the D3h group." (abstract)

**Internal evidence.** The route is: nodeless (C-06), triplet from earlier work, then a symmetry table. It selects A″1 kz ẑ only if λ2 ≪ Δ. Δ is about 1 meV, while the calculated splitting is about 60 meV; nothing estimates λ2/Δ. The paper states the condition, but its own p. 4 argues that an ASOC noticeably larger than Δ probably exists and gives no reason why the in-plane part should be far smaller than Δ.

**Literature.** Knight shift supports d ∥ c [C-004], but that paper proposes E′ with point nodes. Balakirev et al. find Pauli-limited Hc2 along the chains and argue against triplet pairing [C-003]; the paper cites that work only for field values. The STM preprint proposes nodal pz [C-002].

**Alternatives.** A nodal pz or E′ state, if nodes are admitted (C-06); a spin-locked singlet as argued in [C-003].

**Standard practice.** An estimate of λ2 and discussion of contrary evidence. (P-6, P-7)

**Strongest reading.** If the gap is fully open, the pairing is triplet with d ∥ c, and λ2 ≪ Δ on quasi-1D sheets, then A″1 kz ẑ is a consistent candidate within the single-orbital model.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-003; C-004; C-002
- **Would settle it:** A first-principles or experimental estimate of the in-plane ASOC on the pairing sheets relative to Δ.
- **Summary:** A conditional candidate, not shown to be likely.

### D-14: Title: nodeless spin triplet evidenced by µSR

**Claim (verbatim).** "Nodeless spin-triplet pairing in K2 Cr3 As3 evidenced by µSR" (title)

**Internal evidence.** The µSR result is the temperature dependence of σs. The paper says the calculated curves are insensitive to the pairing symmetry for a given nodal structure (p. 3). The triplet part comes from earlier work [19], [20].

**Literature.** TF superfluid density does not determine spin state [C-018].

**Alternatives.** A conventional s-wave state gives the same σs(T); the paper excludes it by the Knight shift, not by µSR.

**Standard practice.** A title should attribute to µSR only what µSR measured. (P-6, P-7)

**Strongest reading.** µSR shows low-temperature saturation of σs, compatible with a nodeless gap; spin-triplet character is taken from other experiments.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** A title and abstract separating the measured saturation from the proposed symmetry.
- **Summary:** µSR here bears on gap nodes only, not on spin parity.

## Group D summary

- Verdicts: 9 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
