# Phase 3: Group A, Model, methods and availability

### A-01: IMFP damping only broadens k⊥

**Check.** Strocov 2003 [C-013] describes final-state damping as a k⊥ broadening. A broadening much smaller than a zone cannot remove a zone-to-zone alternation. It can change peak heights, which this claim does not address.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-013
- **Summary:** Finite escape depth broadens k⊥; zone-scale selection rules are unaffected.

### A-02: Core orthogonalization does not change what governs the interference

**Claim (verbatim).** "Such corrections affect the overall matrix-element magnitude, not the relative sublattice phases that govern this interference." (Sec. III, p. 4)

**Internal evidence.** The two atoms are identical, so a common radial function cannot change their relative phase. It can change the s and p radial integrals by different amounts. The reviewer's reimplementation shows that the ±k0 asymmetry in the model is entirely an s–pz interference (05_methods.md), so it depends on that ratio.

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** None needed: this follows from the form of Eq. (5).

**Standard practice.** Checklist P-15.

**Strongest reading.** Core corrections leave the zone selection rules intact; they can change relative orbital weights and therefore the intra-zone asymmetry and the decay rate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (5); reviewer calculation (05_methods.md)
- **Would settle it:** Repeat the simulation with orthogonalized (or numerical) s and p radial functions and compare the ±k0 ratios.
- **Summary:** Sublattice phases are unchanged, but s/p weights, which set the intra-zone asymmetry, are not protected.

### A-03: Valley position does not change the interference patterns

**Check.** Zone extinction of the Δ-valley state is exact for any k0 on the Δ line (05_methods.md). Peak-height ratios could differ with d orbitals; the claim is read as concerning the pattern.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** reviewer calculation
- **Summary:** Zone extinction along Δ is fixed by symmetry and does not depend on where the minimum sits.

### A-04: Experimental data are publicly available

**Claim (verbatim).** "The experimental data that support the findings of this article are publicly available [38]." (Data Availability Statement, p. 11)

**Internal evidence.** Ref. [38] gives 10.5281/zenodo.8111549.

**Literature.** On 2026-12-26 https://doi.org/10.5281/zenodo.8111549 returned HTTP 404, the doi.org handle API returned code 100 (handle not found) and the Zenodo record API said the identifier is not registered [C-018]. The 2023 paper [18] points to a different deposit, 10.5281/zenodo.7813819 [C-010].

**Alternatives.** The number may be a reserved draft that has not been published, or a typing error. Neither was checked further.

**Standard practice.** Checklist P-1, P-6.

**Strongest reading.** A data deposit is announced; no data could be reached through it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-018
- **Would settle it:** Register and publish the Zenodo deposit, or correct the DOI.
- **Summary:** The cited data DOI was not registered when checked on 2026-12-26.

### A-05: Simulation code is publicly available

**Claim (verbatim).** "The tight-binding photoemission code used for the simulations is publicly available [39]." (Data Availability Statement, p. 11)

**Internal evidence.** The record (v1.1.1) opens and contains the Hamiltonian, form factors and envelope [C-019]. Its example script does not reproduce the figure settings (for instance which parameter set is used for which band), so figure-level reproduction is not guaranteed.

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** None.

**Standard practice.** Checklist P-1.

**Strongest reading.** The code is public.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-019
- **Summary:** The code DOI resolves to an MIT-licensed archive.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
