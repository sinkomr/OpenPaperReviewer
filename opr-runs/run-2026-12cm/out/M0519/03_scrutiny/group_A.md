# Scrutiny, group A: Domain imbalance and its control

### A-01: No zero-field-cooled result is shown or quoted anywhere

**Claim (verbatim).** "we observe spontaneous domain imbalance in FeF2" (Sec. II, p. 2)

**Internal evidence.** Sec. II states the observation and App. B3 says the analysis was done "for different cooling protocols ... and for zero magnetic field", but every diffraction and INS dataset shown follows field cooling (Figs. 1d, 4, 7, 14). No zero-field R or f is given.

**Literature.** Spontaneous imbalance has been reported for a sister compound: Faure et al. find about 4:1 in MnF2 [C-004]. That does not establish it for this crystal.

**Alternatives.** The measured imbalance could be entirely set by the guide-field coils during cooling; nothing shown separates the two.

**Standard practice.** A field-free (or nulled-field) cooling run is the natural baseline (P-6). The reversal in A-05 does not need it.

**Strongest reading.** The imbalance after field cooling is measured; a spontaneous component is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II; App. B3, Figs. 1d, 7
- **Would settle it:** R and f at (2,2,1) after cooling with the field nulled.
- **Summary:** No zero-field-cooled result is shown or quoted anywhere.

### A-02: Reversing the cooling field moves f from 0.65 to 0.38, with the chiral signal inverting

**Claim (verbatim).** "we demonstrate that we can control magnetic domain imbalance in a single crystal of FeF2 by field cooling" (Abstract)

**Internal evidence.** f = 0.65 ± 0.03 and 0.38 ± 0.03 at the same Q for opposite cooling fields (Fig. 14), after warming above TN. The [1,-1,0] value agrees with diffraction (0.63). The difference spectra change sign (Fig. 4a–c), with different noise in the two maps.

**Literature.** An excess moment of piezomagnetic origin has been reported in FeF2 crystals [C-006] (abstract only), a route by which a cooling field could couple to the domains.

**Alternatives.** A polarization-direction or flipper artefact would not change sign with cooling history. A thermal-history effect independent of field is unlikely to move f across 0.5.

**Standard practice.** Each field direction was cooled once, on one crystal (P-18); repetition and a field-magnitude dependence would be useful but are not required for the claim.

**Strongest reading.** The claim as written, for this crystal and protocol.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4, 14; App. E
- **Summary:** Reversing the cooling field moves f from 0.65 to 0.38, with the chiral signal inverting.

### A-03: f = 0.63 follows, but its uncertainty from R is about ±0.03, not ±0.06

**Claim (verbatim).** "Fits to the integrated intensities I+ and I− yield a flipping ratio of R = I+ /I− = 1.58 ± 0.15, corresponding to a domain fraction of f = 0.63 ± 0.06" (Sec. II, p. 2; Fig. 7)

**Internal evidence.** Eq. (B3) with R = 1.58, P = 0.89, κ = 0.81 gives f = 0.629 (reviewer calculation). Inverting at R = 1.73 and 1.43 gives f changes of +0.024 and −0.027; the κ uncertainty adds under 0.005. The quoted ±0.06 matches the uncertainty of 2f − 1, not of f.

**Literature.** The half-polarized nuclear–magnetic interference method is standard.

**Alternatives.** Extinction in a 3.5 g crystal would weaken the stronger (+) channel more and bias R towards 1; it is not discussed. The INS value of 0.65 argues the bias is small.

**Standard practice.** Propagate σR and σκ to f (P-4).

**Strongest reading.** f = 0.63 ± 0.03 (statistical), before any extinction systematic.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (B3); Fig. 7
- **Would settle it:** Explicit error propagation, with an extinction estimate.
- **Summary:** f = 0.63 follows, but its uncertainty from R is about ±0.03, not ±0.06.

### A-04: R = 1 is a valid null; a domain fraction is undefined at 100 K

**Claim (verbatim).** "above the magnetic ordering temperature for FeF2 and results in a flipping ratio of R = 1 ± 0.12 and a domain fraction of f = 0.5 ± 0.07" (App. B3, p. 13; Fig. 7(c,d))

**Internal evidence.** Above TN = 78 K there is no ordered moment, so κ = 0 and Eq. (B3) gives R = 1 for every f. The 100 K data cannot determine f. They do show that the instrument gives no ±Y asymmetry, which is a useful null. The published wording is in the App. B3 paragraph and the Fig. 7 caption.

**Literature.** Follows from Eq. (B3) itself.

**Alternatives.** None needed.

**Standard practice.** Present the 100 K run as an instrumental null on R (P-6).

**Strongest reading.** R = 1.00 ± 0.12 at 100 K, so instrumental asymmetry is below about 0.12.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (B3); Fig. 7(c,d)
- **Would settle it:** Delete the f value for 100 K.
- **Summary:** R = 1 is a valid null; a domain fraction is undefined at 100 K.

### A-05: A refit of digitized Fig. 14 gives f = 0.66 ± 0.03 for the first protocol

**Claim (verbatim).** "results in best-fit domain fractions of f = 0.65 ± 0.03 and f = 0.38 ± 0.03 for the [1, 1̄, 0]- and [1̄, 1, 0]-field cooling procedures" (Sec. V, p. 7; Fig. 14)

**Internal evidence.** Reviewer refit of points digitized by eye from Fig. 14(a,b) with the stated line shape gives f = 0.657 ± 0.027 and splitting 0.074 ± 0.007 meV, correlation −0.66. The ratio of difference amplitudes in Fig. 14(d) to (b) (about 0.78) matches |1 − 2f| of 0.24/0.30.

**Literature.** Expressions follow McClarty et al. [C-003].

**Alternatives.** f and the splitting are anticorrelated (see B-03); the diffraction value fixes f independently for one protocol only.

**Standard practice.** P-23.

**Strongest reading.** As written, given the line-shape model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 14; C-003
- **Summary:** A refit of digitized Fig. 14 gives f = 0.66 ± 0.03 for the first protocol.

### A-06: The difference signal inverts between the two cooling fields, as time-reversed domains require

**Claim (verbatim).** "the manipulation of the domain fraction, changing from f > 0.5 to f < 0.5, directly corresponds to reversing the net magnon chirality that arises from the imbalance of magnetic domains" (Sec. V, p. 7)

**Internal evidence.** Fig. 4(c): the two difference spectra have opposite sign at the same energies, with amplitudes consistent with |1 − 2f|.

**Literature.** Opposite chirality in time-reversed domains is the established symmetry result [C-003].

**Alternatives.** Instrumental asymmetry would not invert with cooling history.

**Standard practice.** P-6 is met by the reversal.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-003
- **Summary:** The difference signal inverts between the two cooling fields, as time-reversed domains require.

### A-07: Stated as consistency; symmetry and prior work allow it, with no direct strain or moment measurement

**Claim (verbatim).** "The magnetic domain control that we demonstrate in this work is consistent with the presence of a small net moment induced by piezomagnetism in a naturally strained portion of the sample" (Sec. VI, p. 7)

**Internal evidence.** No strain or magnetization is measured on this crystal. The claim is only that the control is consistent with piezomagnetism, and the abstract says the response is related to it.

**Literature.** Joshi et al. attribute an excess moment in FeF2 crystals to piezomagnetic origin [C-006] (abstract only; the record carries a correction). Komuro et al. discuss piezomagnetism in MnF2 and CoF2 [C-007] (abstract only).

**Alternatives.** Defect-related or surface uncompensated moments could also couple the field to the domains; nothing in the paper excludes them. This is why only consistency is supported (see A-08).

**Standard practice.** P-7: a strain-dependence test would discriminate.

**Strongest reading.** Piezomagnetism is a symmetry-allowed, literature-backed candidate.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006; C-007
- **Summary:** Stated as consistency; symmetry and prior work allow it, with no direct strain or moment measurement.

### A-08: Field control is shown; residual strain as its source is not measured

**Claim (verbatim).** "Our findings suggest that the small residual strain in an as-grown crystal is sufficient to induce a controllable net moment" (Sec. VI, p. 7)

**Internal evidence.** The data show controllability. Neither the strain nor the net moment is measured, and the sample was mounted on a holder whose thermal-contraction stress is not discussed.

**Literature.** [C-006] supports piezomagnetic excess moments in FeF2 at abstract level.

**Alternatives.** Mounting stress rather than as-grown strain; defect moments.

**Standard practice.** P-7.

**Strongest reading.** An as-grown crystal, as mounted, can have its domain imbalance controlled by a 5 mT cooling field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI
- **Would settle it:** Field-cooling response under controlled uniaxial stress, or magnetometry of the excess moment on this crystal.
- **Summary:** Field control is shown; residual strain as its source is not measured.

### A-09: The 0.17 is derived from literature gzz, λ, ρ and the fitted D, not observed

**Claim (verbatim).** "We observe that this anisotropy is in fact non-zero in FeF2 (∼ 0.17) due to the relation between the g-tensor and the single-ion anisotropy, which we quantify in this work" (Sec. VI, pp. 7–8)

**Internal evidence.** gzz − gxx = 2.24 − 2.07. gzz is fixed from the ZnF2 resonance work and gxx follows from D through the perturbative relation; reviewer recomputation gives gxx = 2.073. No measurement in this paper is sensitive to gzz − gxx on its own.

**Literature.** Source of gzz not read beyond an abstract that does not give the value [C-010].

**Alternatives.** Different λ or gzz would change the number.

**Standard practice.** P-4: no uncertainty given.

**Strongest reading.** The model, with literature inputs and the fitted D, implies gzz − gxx ≈ 0.17.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. C
- **Would settle it:** State it as derived, with the input uncertainties.
- **Summary:** The 0.17 is derived from literature gzz, λ, ρ and the fitted D, not observed.

## Group A summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
