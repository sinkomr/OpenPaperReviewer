# Scrutiny: group D

### D-01: 2D structure as a fingerprint distinguishing pathways

**Claim (verbatim).** "provides a direct fingerprint of phonon-mediated nonlinear excitation pathways and enables their distinction from competing photonic mechanisms." (Sec. V.A)

**Internal evidence.** Fig. 3c separates the TPA line from the discrete-peak patterns. IRRS, a photo-phononic route, gives the same A1 and A2 as IRS.

**Literature.** 2D THz methods for separating pathways are established in the works the paper cites [26], not opened here.

**Alternatives.** Propagation effects [C-006].

**Standard practice.** P-10.

**Strongest reading.** 2D data can reject an instantaneous two-photon drive by the incident field.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; Fig. 3c
- **Would settle it:** A demonstration on data where internal-field effects are modelled and IRS and IRRS predict different peaks.
- **Summary:** It separates instantaneous TPA from IR-assisted models, not IRS from IRRS.

### D-02: Unconventional electron-phonon dressing

**Claim (verbatim).** "suggests an unconventional form of electron-phonon dressing present in lead-halide perovskites." (Abstract)

**Internal evidence.** The measured quantity, if the model holds, is phonon-phonon coupling in an unexcited crystal; no carriers or excitons are involved. The link to electron-phonon coupling is a separate theory for the cubic phase (the data are orthorhombic), with lambda unknown. The paper says relevance must still be established; the abstract states the suggestion without that caveat. The numerical estimate fails (D-05).

**Literature.** Han et al. study quadratic electron-phonon coupling as a model; it does not bear on these data [C-008].

**Alternatives.** Conventional Froehlich polarons, which the paper cites.

**Standard practice.** P-10.

**Strongest reading.** Quadratic electron-phonon coupling is a theoretical possibility worth testing; these data do not point to it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-08
- **Basis:** paper: Sec. V.B; Eqs. 5-8; C-001
- **Would settle it:** Measure phonon frequency shifts after optical injection of carriers, as the paper proposes, and extract lambda.
- **Summary:** Rests on an unestablished coupling, a lattice rather than electron-phonon observable, and a numerically wrong estimate.

### D-03: No linear term allowed under cubic symmetry

**Claim (verbatim).** "one cannot have a term in the Hamiltonian that is linear in Q and electronic (spin and orbital) degrees of freedom." (App. C.1)

**Internal evidence.** Eq. 5, lambda tau1 sigma.Q, is linear in Q and acts on spin and orbital states, and the reviewer finds it even under the stated T and odd-times-odd under P. The sentence probably omits "other than Eq. 5" or "within one band".

**Literature.** Not checked.

**Alternatives.** Wording error.

**Standard practice.** P-12.

**Strongest reading.** No linear coupling exists within a single band doublet.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. C.1; Eq. 5
- **Would settle it:** Reword to say which linear terms are forbidden.
- **Summary:** The sentence as written excludes the paper's own linear interaction.

### D-04: Effective quadratic coupling is non-Froehlich

**Claim (verbatim).** "it is manifestly non-Fröhlich and therefore does not induce a static lattice polarization around a charge carrier." (Sec. V.B)

**Internal evidence.** The reviewer checked i[S,H0] = -H_el-ph and (i/2)[S,H_el-ph] = (lambda^2/Delta) tau3 Q^2: Eq. 6 is right. The conclusion concerns that term only; a carrier in a polar crystal also has Froehlich coupling to LO modes, which this model omits.

**Literature.** Refs. 33, 34 not opened; records match.

**Alternatives.** Not applicable.

**Standard practice.** State the omitted couplings.

**Strongest reading.** The quadratic term by itself produces no static polarization.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 5, 6, C7-C9
- **Would settle it:** State that long-range polar coupling to LO modes is additional.
- **Summary:** The derivation is right, but the statement holds only for this term alone.

### D-05: Stiffness renormalization of 5 THz

**Claim (verbatim).** "Taking Mion ≃ MBr, we obtain" sqrt(2 lambda^2/(M Delta)) "≈ 5 THz" (Eq. 8)

**Internal evidence.** With lambda = Delta/a the quantity is sqrt(2 Delta/(M a^2)). Reviewer's assumed inputs: Delta = 2.3 eV = 3.68e-19 J, a = 5.9 Å, M = 79.9 u = 1.33e-25 kg. 2 Delta = 7.37e-19 J; M a^2 = 1.33e-25 kg x 3.48e-19 m^2 = 4.62e-44 kg m^2; ratio 1.60e25 s^-2; root 4.0e12 rad/s = 0.64 THz. To reach 5 THz (3.14e13 rad/s) needs Delta/a^2 about 4 eV/Å^2, for example a gap of 140 eV at a = 5.9 Å. The likely origin is that 4 rad/ps was read as a frequency in THz (speculation).

**Literature.** Not needed.

**Alternatives.** A different a: at 3 Å (about the Pb-Br distance) the result is 1.3 THz.

**Standard practice.** State inputs and units (P-13).

**Strongest reading.** The renormalization scale is of order 0.6 THz in ordinary frequency under these assumptions.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 7-8; Sec. V.B
- **Would settle it:** Recompute with stated Delta and lattice constant and consistent units.
- **Summary:** The paper's formula gives about 0.6 THz, not 5 THz, for any realistic inputs.

### D-06: Large Omega+/Omega- explains softness and coherence

**Claim (verbatim).** "The substantial ratio Ω+/Ω− predicted for lead-halide perovskites could account for both the anomalous softness of the lattice" (Sec. V.B)

**Internal evidence.** With Omega- = 3 THz and the shift X = 0.64 THz: Omega+ = sqrt(3^2 + 2 x 0.64^2) = 3.13 THz, ratio 1.04. The paper's numbers give sqrt(9 + 2 x 25) = 7.7 THz. The explanation of softness and coherence has no other support.

**Literature.** Not needed.

**Alternatives.** Softer modes give a larger ratio (for Omega- = 0.68 THz, sqrt(0.46 + 0.82) = 1.13 THz, ratio 1.7), but the paper quotes 8 THz from 3 THz.

**Standard practice.** P-8.

**Strongest reading.** Quadratic coupling would stiffen modes somewhat near an excitation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Eqs. 7-8
- **Would settle it:** A corrected estimate and a measurement of phonon shifts under optical excitation.
- **Summary:** With the corrected number the frequency ratio is about 1.05, not about 2.7.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: outlook estimate and its interpretation registered as D-05 and D-06
