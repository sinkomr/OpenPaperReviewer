# Group D: Valley-spin model of the QAH reversal

### D-01: isotropy points to orbital magnetism plus SOC

**Claim (verbatim).** "The isotropic B∥ response in the QAH regime points to interplay between orbital magnetism and spin-orbit coupling" (Abstract)

**Internal evidence.** A two-flavour model (Eq. 1) with out-of-plane orbital moment Mz and Kane-Mele SOC λI accounts for the B⊥ and B∥ phase boundary near ν = 1. The model omits in-plane orbital coupling on the strength of the isotropy (SI 8.2), so isotropy is an input. By the C3 argument under C-05, isotropy at order B² does not select this mechanism. SI 8.2 states that the model needs the K-valley band to have C = −1, opposite to the paper's Hartree-Fock result; the main text does not say so.

**Literature.** The model and its elliptic boundary follow [C-003], which reports the same sign conflict.

**Alternatives.** An in-plane orbital contribution isotropic by symmetry; interaction-driven free-energy terms; domain dynamics. None is tested.

**Standard practice.** P-18 not met; P-8 partly.

**Strongest reading.** The competition of SOC with an orbital moment is a consistent phenomenological description of the B∥ dependence of the boundary; isotropy does not discriminate it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: Abstract, SI 8.2, fig. S10; C-003
- **Would settle it:** a test of the model on data it was not fitted to, or a measurement that separates spin from orbital coupling (for example a controlled change of SOC, or the predicted size of the in-plane orbital term).
- **Summary:** The model is consistent with the boundary, but isotropy is symmetry-expected and does not point to it.

### D-02: elliptic boundary matches experiment

**Claim (verbatim).** "we obtain a simple relation of the critical B⊥ and B∥ that matches well with the experimental phase boundary at various fillings" (Discussion)

**Internal evidence.** Derivation check: E+ = E− gives |d₋ − d₊| = 2(Mz/μB)·μB B⊥, the focal relation of an ellipse with semi-axes a = λI/2Mz and b = a·√(1 − (Mz/μB)²), as Eq. (2) states (P-4). Fig. S10A fits it at five fillings from ν = 0.996 to 1.029, with two free parameters per filling and a few points each. Fig. 1I has boundaries down to ν ≈ 0.956 (about 0.1 T at the lowest), and the loops of Fig. 2A are at ν = 0.98. The fitted-model maps (fig. S10E) show C = −1 for all B⊥ > 0 below ν ≈ 0.996, where the data show a C = +1 window at low B⊥; SI 8.2 attributes this to metastable states.

**Literature.** Same form as [C-003].

**Alternatives.** Any smooth closed boundary quadratic in the fields would fit two parameters per filling.

**Standard practice.** P-21: the fit is not tested on independent data.

**Strongest reading.** Near ν = 1.00 to 1.03 the measured boundary is well described by an ellipse.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: figs. S10A, E; Fig. 1I; Fig. 2A; SI 8.2
- **Would settle it:** the boundary at ν = 0.96 to 0.99, including equilibrium versus metastable branches, compared with the model.
- **Summary:** The ellipse fits only ν ≈ 1.00 to 1.03; the filling of the headline loops lies outside it.

### D-03: SOC strength 60 μeV

**Claim (verbatim).** "The extracted SOC strength is around 60 μeV, in good agreement with previous experimental values of 40-120 μeV in multilayer graphene" (Discussion)

**Internal evidence.** Recomputed from fig. S10A semi-axes: λI = 2Mz·a with Mz/μB = √(1 − (b/a)²). At ν = 0.996 (a ≈ 0.6, b ≈ 0.23 T) λI ≈ 64 μeV; at 1.029 (a ≈ 0.76, b ≈ 0.58 T) ≈ 57 μeV. No uncertainty (P-16). The value assumes g = 2, spin-only in-plane coupling and the model of D-02.

**Literature.** 40 μeV in hexalayer [C-003], about 50 μeV in trilayer [C-008, which carries a published correction], a lower bound of 120 μeV in tetralayer [C-007].

**Alternatives.** An in-plane orbital term would change the extracted λI.

**Standard practice.** P-20: the quoted range matches the literature opened.

**Strongest reading.** A model-dependent λI ≈ 60 μeV near ν = 1, inside the reported range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: fig. S10; C-003; C-007; C-008
- **Would settle it:** an independent measurement of λI in this device.
- **Summary:** The arithmetic holds, but the value is model-dependent and has no uncertainty.

### D-04: hysteresis model reproduces Fig. 2A and H

**Claim (verbatim).** "The calculation reproduces the key features of Fig. 2, A and H." (Discussion)

**Internal evidence.** Fig. S11E reproduces the reversal between 0.14 and 0.2 T and the rise then fall of BC. Its BC is about 0.15 T at B∥ = 0 (data 0.03 T) and 0.03 T at 1 T (data 0.13 T). Parameters λI = 60 μeV, Mz = 0.9 μB and a switching threshold of 0.015 T are set by hand; SI 8.3 says a pure instability criterion fails.

**Literature.** Not needed.

**Alternatives.** Nucleation and domain-wall motion, not modelled.

**Standard practice.** P-21.

**Strongest reading.** Qualitative sequence reproduced; coercive fields differ by factors of about 4 to 5 at both ends.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: figs. S11E, S12E; Fig. 2A, H
- **Would settle it:** an overlay of model and measured BC(B∥) with the threshold fitted once.
- **Summary:** The trend is reproduced qualitatively, not the magnitudes.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
