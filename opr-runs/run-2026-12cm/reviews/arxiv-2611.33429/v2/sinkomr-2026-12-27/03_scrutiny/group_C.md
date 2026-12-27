# Group C: Linear theory

### C-01: Gravity-induced whirling resonance

**Claim (verbatim).** "A minimal theory shows how gravity-induced curvature renormalizes the elastic stiffness and gives rise to a whirling resonance frequency" (Abstract; Eqs. (1)-(3))

**Internal evidence.** The linear theory as defined (base stress = centrifugal only) is internally sound: an independent Rayleigh-Ritz solution reproduces the flat limit (So = 18.8), the stress fraction 0.56, the shell fraction tending to 0.43, and, with bending kept in the base sag, the Fig. 3b circles to about 1% (Topic 4). The base stress omits the sag term (dŵ0/dr)² of Eq. S12. Relative to the centrifugal stress it is of order (Gr/ε)²/So³ (O(1) at threshold, as the SI says); in the operator it is as large, (Gr/ε)²/So², as the shell term that produces the resonance. With it kept in an axisymmetric von Kármán base state, none of the 17 measured sheets (own α and ν) has a root m²So = λ at any spin; λ/(m²So) is 0.52-0.61 at the measured So. For α = 0.2 a root exists only for Gr/ε below about 64 (about 43-185 over α = 0.13-0.32).

**Literature.** The SI cites work on curved shells (SI refs 4-7); it was not opened and nothing here relies on it.

**Alternatives.** At the measured spins this base state is in hoop tension throughout. At lower spins, including where the paper's theory puts the onset, its rim is compressed and a real sheet would flute; a fluted base state could restore a root, and this was not tested. Aerodynamic forcing could also select onset.

**Standard practice.** Keep all terms of equal order or show they cancel or are small (P-13).

**Strongest reading.** A linearized model that keeps the sag only in the shell coupling, and not its own stretching stress, predicts a gravity-raised whirling threshold.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI S11, S18-S22 and last paragraph of the perturbation section
- **Would settle it:** The eigenvalue solved on a base state that includes sag-induced in-plane stress (or a fluted base state), with the root m²So = λ shown.
- **Summary:** The resonance is obtained only with the sag stretching stress left out of the base state.

### C-02: Geometric mean, thickness independence

**Claim (verbatim).** "whirling resonance frequency that is a fractional-power geometric mean of elastic and gravitational frequency scales, and is independent of the sheet thickness in the gravity-dominated limit" (Abstract; Eq. (4))

**Internal evidence.** Substituting Eq. (3) gives Ω² = c2 g^(2/3) ρ^(-1/3) (E/12(1-ν²))^(1/3) R^(-4/3): h cancels and the units are s^-2. Digitising Fig. 3b recovers the listed thicknesses and, for the 10 VPS points, Ω ∝ h^(0.07±0.19) (flat plate: 1; prediction: 0) and Ω ∝ R^(-0.84±0.15) (prediction: -2/3). By dimensional analysis any membrane-limit threshold set by gravity has this form.

**Literature.** Consistent with membrane dimensional analysis.

**Alternatives.** An aerodynamic threshold could also be nearly independent of h; the data do not exclude it.

**Standard practice.** Vary h at fixed R and material and plot Ω directly (P-12).

**Strongest reading.** The claim as a statement about the minimal theory, with experimental support for weak thickness dependence in VPS. Whether that theory has a root once all same-order terms are kept is judged in C-01.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (4), Fig. 3b
- **Summary:** The algebra is exact and VPS data show no thickness dependence within error.

### C-03: Two regimes

**Claim (verbatim).** "for Gr/ϵ ≪ 102 , the onset of retrograde whirling is independent of this parameter, but shows a marked dependence when Gr/ϵ ≫ 102" (p.4)

**Internal evidence.** The circles are flat below Gr/ε of about 1e2 and rise above it; the independent solution agrees. The SI places the crossover at 1e3-1e4, where the bending and shell fractions cross, which is a different measure of the same broad crossover.

**Literature.** Not applicable.

**Alternatives.** None within the model.

**Standard practice.** Adequate; the limitation of the model is judged in C-01.

**Strongest reading.** The claim as written, within the linear model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Independent solution gives the same plateau and growth.

### C-04: White circles

**Claim (verbatim).** "The white circles are the theoretical prediction from linear perturbation analysis, multiplied by a prefactor of ≈ 5.5 to align with the experimental results." (Fig. 3 caption)

**Internal evidence.** Reading the circles and dividing by 5.5 matches an independent solution at Gr/ε = 111, 3e3 and 1e4 to about 1% (21.8, 146, 456), provided the base sag includes bending (Eq. S11), not the bending-free form of S18, which would give values up to about 2.4 times as high near Gr/ε = 300-3000.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** State which base state the code uses (P-13).

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Reproduced independently to about 1% when base-state bending is kept.

### C-05: Neglected term only changes prefactor

**Claim (verbatim).** "notice that the magnitude of the neglected term reaches O(1) at the whirling threshold. Nevertheless, the scaling remains true and the exact solution will only alter the prefactor." (SI, perturbation section)

**Internal evidence.** No solution with the term is shown. Dimensional analysis supports half of the statement: if a membrane-limit root exists, So ∝ (Gr/ε)^(2/3) follows. It does not show that a root exists. The calculation of Topic 4, with the axisymmetric base state, finds none for any measured sheet.

**Literature.** None cited.

**Alternatives.** A fluted base state, or another branch or mode, might restore the root; untested by the paper and by this review. The SI states openly that the term is O(1), but the conclusions rely on the scaling surviving.

**Standard practice.** An O(1) neglected term calls for a numerical check (P-13).

**Strongest reading.** The exponent is fixed by dimensions if the resonance survives in the fuller problem.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI, last paragraph of the perturbation section
- **Would settle it:** The exact solution, showing that a root exists and where.
- **Summary:** Asserted only; in an axisymmetric check the full base stress removes the root.

### C-06: Stress fraction

**Check.** The independent solution gives a centrifugal-stress fraction of 0.56-0.57 of λ = m²So for m = 2, ν = 0.5, α = 0.2, so bending or shell terms must supply the rest.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1
- **Summary:** Independent solution gives 0.56-0.57.

### C-07: Alpha sensitivity

**Claim (verbatim).** "although α ranged over [0.13, 0.32], the prefactor only varied ±15% of its mean" (p.4)

**Internal evidence.** Independent solution at α = 0.13, 0.2, 0.32: at Gr/ε = 1e5 So = 2991, 2753, 2532 (±9%); at 1e4: 586, 456, 451; at Gr/ε = 0: 14.8, 18.8, 35.2.

**Literature.** Not applicable.

**Alternatives.** The statement may refer to the gravity-dominated prefactor only.

**Standard practice.** Give the regime.

**Strongest reading.** About ±15% or better in the gravity-dominated regime.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4
- **Would settle it:** The computed prefactor against α at several Gr/ε.
- **Summary:** True at large Gr/ε; near the flat limit the threshold varies by a factor of 2.4.

### C-08: Added mass at resonance

**Claim (verbatim).** "the associated inertial loading vanishes at resonance when the pattern is stationary relative to the ambient air" (p.6, conclusion)

**Internal evidence.** The paper qualifies it with "in quiescent air" in footnote 19 and reports ρaR/(ρh) = 0.04-0.35. Measured patterns have Ωs/Ω = 0.1-0.3, not zero.

**Literature.** A spinning disc drives a swirling boundary-layer flow that loads it [C-002], so the air next to the sheet is not quiescent.

**Alternatives.** Entrained swirl or added mass could shift the threshold.

**Standard practice.** Vacuum or reduced-pressure control (P-4, P-14).

**Strongest reading.** In still air a lab-stationary pattern has no unsteady inertial load.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.6, footnote 19; C-002
- **Would settle it:** The same sheets spun in partial vacuum.
- **Summary:** Holds for still air, but a spinning disc entrains swirl and measured patterns are not stationary.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
