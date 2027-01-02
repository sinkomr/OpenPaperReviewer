# Group F

### F-01: Puddles dominate; disorder stabilizes quantization

**Claim (verbatim).** "electron–hole puddles dominate charge transport in this regime, highlighting the essential role of impurity disorder in stabilizing quantized critical transport." (Abstract)

**Internal evidence.** No measurement images or counts puddles, and disorder is not varied. Fig. 4c, d are schematics. The model (Eqs. 4–6) takes the observed σxx as input to fix n*/nimp = 1/300, so it cannot predict σxx; its one further output, a 15.2 V gate width, differs from the quoted 3 V, and the measured width depends on the tolerance chosen (F-06).

**Literature.** The self-consistent theory gives a sample-dependent minimum conductivity and states it is not universal, and is stated to need n*/nimp ≫ 0.01 [C-004]; 1/300 = 0.0033. The source of C reports 2–5 e2/h per surface for Bi2Se3 [C-005], not a fixed e2/2h.

The paper words the mechanism as a proposal on p. 7, but the abstract and conclusion state it as revealed and demonstrated.

**Alternatives.** Two surface Hall transitions in a random-mass network [C-002, C-018]; a gapless Dirac surface whose conductivity depends on size and temperature [C-016, C-017]; residual bulk or side-surface conduction. None is tested.

**Standard practice.** P-18, P-5, P-6 not met.

**Strongest reading.** Disorder-induced puddles are a possible contributor to conduction on gapless surfaces; the data do not show that they dominate or that they stabilize σxx at e2/h.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. 4–6, Fig. 4; C-004; C-005
- **Would settle it:** Disorder-controlled series of films (or thickness and doping series) showing σxx against measured puddle density or mobility.
- **Summary:** The mechanism rests on a fit to the observed value, outside the theory’s stated range, with no independent test.

### F-02: Graphene minimum and puddles

**Check.** Puddles at the Dirac point were imaged [C-014]. The minimum conductivity near 4e2/h is not universal in the theory the paper itself uses [C-004].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7; C-004; C-014
- **Would settle it:** Wording as a sample-dependent value.
- **Summary:** Puddles are established; 4e2/h is typical of some samples, not a fixed value.

### F-03: Fluctuations too small to conduct at 0 T

**Claim (verbatim).** "Although energy fluctuations exist [30,31], they are insufficient to induce surface conduction." (Results, p. 8)

**Internal evidence.** The zero-field state is insulating (Fig. 1). But the paper's own numbers on p. 9 give a fluctuation E_F of 12.7 meV against Δex ~10 meV stated as half the gap: fluctuations exceed the gap edge, which in this picture would put electron and hole puddles in the 0 T state. Eq. 6 as written gives 13.3 meV.

**Literature.** The tunneling study reports ~10 meV Dirac-point fluctuations beside a mean half-gap near 30 meV in Cr-doped films [C-006], which would fit the claim better than the paper's own estimate.

**Alternatives.** The estimates of E_F or Δex may be wrong by factors of order one, or localized states may block conduction. The observed zero-field insulation (Fig. 1) itself shows that no surface conduction is induced.

**Standard practice.** P-10, P-11.

**Strongest reading.** At zero field the fluctuations do not produce measurable surface conduction (Fig. 1); the paper's energy estimates do not show that this is because they are small compared with the gap.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 8–9, Eq. 6; C-006
- **Would settle it:** Consistent, sourced values of fluctuation amplitude and gap for these films.
- **Summary:** Zero-field insulation is observed, but the paper’s own estimates put fluctuations above the half gap, so the stated reason needs correcting.

### F-04: C = 150 and n*/nimp = 1/300

**Claim (verbatim).** "we take the average value C = 150. Combining this with the experimentally observed IPQ state yields a characteristic ratio of 𝑛∗ /𝑛𝑖𝑚𝑝 = 1/300" (Results, p. 8)

**Internal evidence.** 0.5/150 = 1/300, so the arithmetic follows. 150 is neither the arithmetic (165) nor geometric (95) mean of 30–300, and the range alone makes the ratio uncertain by a factor of ten (1/60 to 1/600).

**Literature.** [33] gives 30 < C < 300 for rs of 0.05–0.2 on Bi2Se3 on SiO2 [C-005]; these are not the films here. The theory requires n*/nimp ≫ 0.01 [C-004] (stated for graphene), and n* is there a computed function of nimp, not a free fit.

**Alternatives.** Any (C, n*/nimp) pair with product 0.5 reproduces the input.

**Standard practice.** P-18 not met.

**Strongest reading.** If Eq. 4 applied with C = 150, the observed value would correspond to n*/nimp = 1/300.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 4; C-004; C-005
- **Would settle it:** Self-consistent calculation of n* for these films from measured nimp, rs and d.
- **Summary:** Arithmetic is right; the ratio is a fit to the data, uncertain tenfold and outside the theory’s range.

### F-05: 12.7 meV fluctuation

**Claim (verbatim).** "This same impurity density produces 𝐸𝐹𝑓𝑙𝑢𝑐 ~ 12.7 meV, by using a 𝜐𝐹 = 2.9 𝑒𝑉 ∙ Å" (Results, p. 9)

**Internal evidence.** Eq. 6: ħvF·sqrt(π·nimp/150) = 2.9e-10 eV·m × sqrt(π × 1e17 m⁻² / 150) = 13.3 meV, not 12.7 (which follows with C = 165). Eq. 4 is per surface, so g = 1 belongs in Eq. 5 with that n*, giving sqrt(4π n*) and 18.8 meV.

**Literature.** The preprint of [30] gives v ≈ 3.3 eV·Å and J* = 145 meV·nm² [C-006] (14.5 meV half gap at 0.1 nm⁻²); 2.9 eV·Å was not found there. The published version was not opened.

**Alternatives.** Not applicable.

**Standard practice.** P-11 not met.

**Strongest reading.** The estimate is of order 13–19 meV for the stated inputs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 6; C-006
- **Would settle it:** Corrected value with stated C, g and vF.
- **Summary:** The stated inputs do not give 12.7 meV.

### F-06: ±5% tolerance improves agreement

**Claim (verbatim).** "Allowing for a ± 5% deviation from e2/h, the observed plateau width aligns more closely with the model prediction." (Results, p. 9)

**Internal evidence.** Predicted 15.2 V = 9.5 V × (12.7/10)². Within 1 ± 0.05 the 14 T curve of Fig. 4a spans about 27 V (about −12 to 15.5 V). That is nearer to 15.2 V than 3 V is (factor 1.8 above, against 5 below), so the sentence is literally true, but it overshoots; ±2% gives about 15 V and ±1% about 11 V. The agreement is set by the chosen tolerance.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** P-11, P-12 not met. The relation ΔVg ∝ E² also assumes gapless Dirac density of states for the QAH window, which is measured where the ideal density of states is zero.

**Strongest reading.** A 5% tolerance brings the width closer to the prediction in ratio, overshooting it; this is not a test of the model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; p. 9
- **Would settle it:** A tolerance fixed in advance, and a model that predicts the σxx(Vg) curve itself.
- **Summary:** At ±5% the width is about 27 V: nearer the 15.2 V prediction than 3 V is, but not agreement, and set by the tolerance.

### F-07: Higher impurity density favours IPQ

**Claim (verbatim).** "a higher impurity density supports the emergence of IPQ state. This explains why quantized criticality is more consistently observed in doped MTIs" (Results, p. 9)

**Internal evidence.** Eq. 6 gives the size of fluctuations, not whether σxx takes the value e2/h. In Eq. 4 raising nimp at fixed n* lowers σxx. No sample series is measured.

**Literature.** The cited works report ρxx ≈ h/e2 at field-, gate- or coercivity-driven critical points [C-009, C-012]; they do not test this relation.

**Alternatives.** The value near h/e2 in doped films may follow from critical transport of chiral modes, independent of puddle density.

**Standard practice.** P-5, P-6 not met.

**Strongest reading.** It is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 4, 6; C-009; C-012
- **Would settle it:** σxx at σxy = 0 across films with different measured impurity densities.
- **Summary:** No disorder dependence is measured or derived.

### F-08: Cd3As2 deviations

**Check.** [34] reports ρ near h/e2 for 18 and 22 nm Cd3As2 films, ≈0.8 h/e2 in the 22 nm one, and shades ±20% [C-007]. It does not claim quantization or call the films cleaner than these.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9; C-007
- **Would settle it:** A mobility comparison.
- **Summary:** The 20% figure is there; the framing as failed quantization in a cleaner system is the paper’s.

## Group F summary

- Verdicts: 0 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-04, F-05
- Registry changes made in this phase: none
