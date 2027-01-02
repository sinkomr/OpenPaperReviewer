# Group F: Dispersion and interpretation

### F-01: Scaling suggests Dirac-like dispersion

**Claim (verbatim).** "a scaling between effective mass and Fermi wavevector that suggests a regime with Dirac-like dispersion" (Abstract; Sec. V)

**Internal evidence.** α-M masses rise with kF across y = 1, 0.25, 0.05, 0 (E-03). These are four different materials: Y and Lu are isovalent, so the paper argues substitution does not move the chemical potential but changes band slopes. A single vF then need not exist.

**Literature.** The method is taken from RhSb3, where four crystals of one compound differ in carrier density [C-002]; in graphene one device was gated [C-006]. Neither condition holds here. ARPES and DFT report Dirac points at K in related compounds [C-010], [C-011], which makes a Dirac orbit plausible.

**Alternatives.** Parabolic bands whose mass is renormalized differently with composition, for example near the CDW.

**Strongest reading.** Lu/Y alloying raises α mass and frequency together, in a way compatible with a linear band whose filling changes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9b; paper: Sec. IV; C-002; C-006
- **Would settle it:** Gating, pressure or doping of one composition, or DFT showing the α orbit on a linear band with nearly composition-independent vF.
- **Summary:** The correlation is compatible with Dirac-like bands but does not demonstrate one band’s dispersion.

### F-02: Incompatible with a parabolic band

**Check.** m(F) of one band is constant if parabolic only when F is changed without changing the band. Here composition changes, and the paper says band slopes or electron–phonon renormalization may change with it. A parabolic band with composition-dependent curvature gives the same points.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9b; paper: Sec. IV
- **Would settle it:** As for F-01.
- **Summary:** Mass differences between different alloys do not test the shape of one band.

### F-03: Fermi velocity

**Check.** Refitting the four plotted α-M points gives (2.45 ± 0.44)×10⁵ m/s with intercept −0.02 ± 0.5, as quoted. With the refitted masses and frequencies the same construction gives (3.4 ± 0.6)×10⁵ m/s, intercept −0.6 ± 0.7. The points come from different materials (F-01). Minor: Sec. III makes the fit conditional ("If this is indeed from a linear dispersing Dirac point") and allows for error in the masses; neither the abstract nor the conclusion quotes vF, and the Dirac reading itself is judged in F-01.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9b; C-002
- **Would settle it:** A velocity from ARPES on the same band, or from tuning one composition.
- **Summary:** The arithmetic reproduces, but the masses and the one-band assumption do not support a band velocity.

### F-04: Crossover to massive carriers

**Claim (verbatim).** "saturates to a constant effective mass as the charge carriers are removed, which indicates a cross-over from relativistic Fermions to a more conventional massive particle almost certainly due to the presence of a gap in the Dirac band dispersion." (Sec. I; restated in Sec. III and Sec. V)

**Internal evidence.** The constant-mass points are the SdH Ta series (83–127 T); the rising ones are the dHvA Y/Lu series (125–232 T). At the junction the two methods differ by 0.05 me for the same composition, about the size of a crossover signature. Nb and Ta are isovalent, so no carriers are removed, and the paper proposes that Ta raises the gap Δ through spin–orbit coupling; the three points then belong to bands with different Δ and perhaps vF. In my refit the Ta-series masses are not constant: 0.219, 0.208, 0.197 me. The refit also shrinks the method offset to about 0.02 me and puts all seven α masses on one rising sequence with F, shallower below 125 T; three points from Ta-substituted compounds, one below 100 T, do not show saturation or a gap.

**Alternatives.** Composition-dependent band parameters, or method offset.

**Standard practice.** A crossover is shown by tuning one band through it (P-14).

**Strongest reading.** Ta substitution shrinks the α orbit with little change of mass (about 10 % or less). No narrower form of a relativistic-to-massive crossover is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Table II; paper: Fig. 9b; paper: Sec. IV
- **Would settle it:** Masses for one composition family over a wide F range by one method, with a fit of m² = (ħkF/vF)² + (Δ/vF²)².
- **Summary:** The flat part comes from Ta-substituted samples measured by another method, in which no carriers are removed and the gap is argued to change.

### F-05: Ta shrinks pockets through spin–orbit gap

**Check.** The paper calls this a plausible reason. A larger gap changes the pocket area only for a fixed chemical potential, which is not established; a bandwidth or crystal-field change with Ta would also do it. The gap values quoted from Ref. [76] could not be checked (abstract only) [C-009].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; C-009
- **Would settle it:** DFT Fermi-surface areas for Y(Nb1−xTax)6Sn6.
- **Summary:** No calculation links the gap to the observed frequencies.

## Group F summary

- Verdicts: 0 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
