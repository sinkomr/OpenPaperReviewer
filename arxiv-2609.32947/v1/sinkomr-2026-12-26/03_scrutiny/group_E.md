# Group E: mechanism

### E-01: In-plane vortex criterion at low temperature

**Check.** √5 × 16.9 nm = 37.8 nm recomputes; 45 and 70 nm exceed it, with ξ taken at 2 K, far below the temperatures of interest.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Correct at 2 K only.

### E-02: Mechanism applies to every sample

**Claim (verbatim).** "Therefore, this concept is applicable to all presented samples." (p. 4)

**Internal evidence.** The paper's own numbers: ξ = 53.5 nm at 0.9 Tc, so √5 ξ = 120 nm, larger than every Nb layer (30, 45, 70 nm), and it grows toward Tc. By the stated criterion no sample holds in-plane vortices anywhere in the window of the enhancement. Correcting ξ(2 K) to ξ(0) lowers 120 nm only to about 100 nm.

**Literature.** The criterion is textbook thin-film physics, cited by the paper to Tinkham (not opened).

**Alternatives.** Misalignment gives out-of-plane vortices, whose axis is parallel to the spin-current gradient; the force invoked needs an axis normal to it (E-03). The paper's reply is that tilted vortices keep an in-plane component; in a film this thin a vortex is expected to stay close to the normal, and no estimate of any in-plane part is given (reviewer's judgement).

**Standard practice.** The vortex configuration would be established by angle-dependent measurements (P-24).

**Strongest reading.** In-plane vortices may exist at low temperature in the 45 and 70 nm films, where the effect is absent.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** Damping and resistance against field angle at the peak temperature.
- **Summary:** The paper's ξ(T) excludes in-plane vortices in all samples where the effect occurs.

### E-03: Force from a spin accumulation gradient

**Check.** Adachi et al. derive longitudinal vortex motion driven by a spin accumulation gradient, with spin polarized along the vortex axis [C-012]; the paper's wording is consistent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-012
- **Summary:** The cited theory provides such a force.

### E-04: Driven vortices provide the channel

**Claim (verbatim).** "These mobile vortices, driven by an orthogonal gradient in the spin accumulation, provide the additional channel for spin-angular-momentum dissipation." (p. 3)

**Internal evidence.** No measurement isolates vortex motion, and in-plane vortices are excluded by the paper's criterion (E-02). The force needs spin polarized along the vortex axis, taken as the static field direction (p. 4). In pumping (m×dm/dt) that component is of order θ² (θ = precession angle); the transverse ones are of order θ. Vortex dissipation driven by the gradient of the static component goes as its square, θ⁴, against a precession energy of order θ². A reply is that the θ² longitudinal current is itself angular momentum lost by the magnet. But its size is set by transverse spin absorption; a better longitudinal sink only lowers the longitudinal back-flow, itself of order θ² when spin relaxation is not very slow. So the change in linewidth vanishes at small angle. This assumes small-angle, linear-response FMR and coupling only to the vortex-axis component, as in the cited theory. The motion is also along the gradient [C-012], across only 30-70 nm.

**Literature.** Adachi and Taira treat a given dc spin accumulation [C-012; C-007]; neither computes FMR damping.

**Alternatives.** Coherence effects (D-01); field-dependent broadening (A-03); triplet pumping [C-002].

**Standard practice.** Power and angle dependence and a vortex-free control (P-6, P-24).

**Strongest reading.** Vortices may affect the linewidth through other routes (spin flip in cores, stray-field inhomogeneity, transverse spin-orbit coupling); the driven-motion mechanism is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 3; paper: p. 4; C-012
- **Would settle it:** A linear-response theory with transverse spin absorption by vortices, and rf-power and field-angle dependence.
- **Summary:** No direct evidence, and the proposed drive does not change small-angle damping at leading order.

### E-05: Vortex-glass temperatures match the width

**Claim (verbatim).** "the vortex-glass transition occurs 0.1–1 K below Tc [25, 26], in quantitative agreement with the width of the observed damping maximum." (p. 4)

**Internal evidence.** The observed widths are about 0.5 K.

**Literature.** Altanany et al. (Nb films, perpendicular field) list Tg = 7.15 K at 0.1 T against Tc = 7.71 K (8.5 nm), but 5.35 K at 1 T against 8.43 K (44 nm) [C-013]. Villegas and Vicent study Nb/Cu superlattices in perpendicular field, with Tg near 4 K at 0.11 T [C-011]. The interval depends strongly on field, thickness and orientation.

**Alternatives.** Any scale of order 0.1 Tc would agree equally well.

**Standard practice.** Compare at matched field orientation and value.

**Strongest reading.** At low perpendicular fields Tg can lie within 1 K of Tc.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-011; C-013
- **Would settle it:** Vortex-glass analysis of these films in the FMR geometry.
- **Summary:** True for some low perpendicular fields; not a general Nb value.

### E-06: Spin Seebeck work detected vortex coupling

**Claim (verbatim).** "spin Seebeck experiments near Tc , which detected a coupling between spin currents and vortex motion in the vortex-liquid phase via the vortex Nernst effect" (p. 4)

**Internal evidence.** Imported by citation.

**Literature.** Umeda et al. report a signal of sign opposite to the vortex Nernst effect and attribute it to the quasiparticle coherence peak, not to vortex coupling [C-008]. Sharma et al. report a sign reversal of the vortex Nernst signal and attribute it to the coherence peak together with vortex-ferromagnet coupling [C-009].

**Alternatives.** Coherence-peak spin Seebeck effect, the reading of Ref. 30. The paper cites both jointly, and Ref. 31 carries the support.

**Standard practice.** Report each source's own attribution.

**Strongest reading.** One of the two cited works reports such a coupling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-008; C-009
- **Would settle it:** Cite Ref. 30 as a coherence-peak result and discuss it as an alternative.
- **Summary:** Ref. 30 attributes its peak to the coherence effect.

### E-07: Narrowness from the flux-flow fraction

**Claim (verbatim).** "The fraction of the film driven into the vortex-creep regime, ρf /ρn = H/Hc2 (T ), scales as (1 − T /Tc )−1 and therefore grows by about an order of magnitude between 0.9 Tc and Tc" (p. 4)

**Internal evidence.** (1−0.9)/(1−0.99) = 10, but the expression diverges at Tc and must saturate at 1. ρf/ρn = H/Hc2 is the free flux-flow resistivity, not a creep fraction; the measured R/Rn is orders of magnitude lower over most of the window (Fig. 3). For H nearly parallel to the film the relevant component and critical field are not those of the formula.

**Literature.** The relation is the Bardeen-Stephen estimate the paper cites.

**Alternatives.** Not applicable.

**Standard practice.** Evaluate the fraction with the actual perpendicular field component (P-14).

**Strongest reading.** The flux-flow fraction rises steeply near Tc.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; paper: Fig. 3
- **Would settle it:** The measured flux-flow resistance at the FMR fields in place of the estimate.
- **Summary:** A free-flow formula does not give the creep fraction or the decline at Tc.

### E-08: Size consistent with normal-like efficiency

**Claim (verbatim).** "The observed excess damping of 12–17 % is thus consistent with a vortex-motion channel whose efficiency is comparable to that of normal-state spin absorption" (p. 4)

**Internal evidence.** No numbers: excess = fraction × efficiency, and neither the vortex fraction at the peak nor the Nb share of αn is given. With comparable efficiency, the excess cannot exceed about the vortex fraction times the Nb part of the damping.

**Literature.** No source.

**Alternatives.** Any mechanism of this size.

**Standard practice.** A written estimate with the measured fraction (P-14).

**Strongest reading.** The size is not excluded on general grounds.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** An order-of-magnitude estimate from measured vortex density and spin mixing conductance.
- **Summary:** No calculation supports the consistency.

### E-09: Model reproduces the enhancement

**Claim (verbatim).** "we find that the temperature dependence of the spin conductivity σxx (s) reproduces the enhancement in αeff if the in-plane vortex contribution δσxx (s) is included" (p. 4; Fig. S6)

**Internal evidence.** Fig. S6a, solid curve: flat at 1.12 from T/Tc = 0.8 to 0.96, then falling monotonically. There is no peak; the low-temperature drop is a dashed hand-added 'expected behavior'. Eq. (S9) has δσ ∝ µs², so it vanishes in linear response, and the curve uses µs = 2 Tc0 (also the illustrative value in Ref. 18), about 1.4 meV for Tc0 = 7.9 K. A pumped accumulation cannot exceed about ħω, 83 µeV at 20 GHz; even that bound cuts the 12 % to below 0.1 %. rgap = 0.02 is fitted; with the cited value 1 the term is about 7 times smaller. Taking ħ = kB = Tc0 = 1, I could not reproduce the plotted amplitude from Eq. (S9) (factor about 8 or more, depending on the T prefactor); the verdict does not rest on this. σxx is never converted to α.

**Literature.** Ref. 18, whose framework is invoked, states that fluctuations give no divergent contribution to the diagonal spin conductivity and sets it to the normal value [C-007] (preprint v2).

**Alternatives.** Not applicable.

**Standard practice.** A model to be compared would predict α(T) with realistic drive (P-12, P-14, P-15).

**Strongest reading.** With chosen parameters a calculated term raises σxx below the mean-field Tc.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S6a; paper: Eq. (S9); C-007
- **Would settle it:** A linear-response calculation of α(T) that shows the peak without a drawn segment.
- **Summary:** No peak is calculated, and the term vanishes for realistic spin accumulation.

### E-10: Mobile vortices are an additional channel

**Claim (verbatim).** "indicating that mobile Abrikosov vortices provide an additional channel for spin-angular-momentum dissipation." (abstract; title)

**Internal evidence.** Three supports: the coincidence with the resistive tail (C-04, not established), the exclusion of quasiparticles (D-01, only in part) and the model (E-09, contradicted). The excess itself is resolved only in one sample (B-01).

**Literature.** Coherence peaks [C-003; C-004] and enhanced pumping into Pt sinks through Nb, ascribed to triplet currents in stacks like this one [C-002], give damping increases below Tc without vortices. The paper dismisses coherence peaks on width, which the opened sources bear out (D-02). It does not mention the second, though the reported enhancements grow monotonically on cooling [C-005], unlike the narrow feature.

**Alternatives.** Coherence peak; triplet pumping; field-dependent broadening [C-010]; thermometry offset. None is excluded by measurement.

**Standard practice.** A new channel needs a control that switches vortices on and off at fixed temperature: field angle, field history, rf power, a Pt-free stack (P-6, P-9, P-10, P-25).

**Strongest reading.** A small damping excess exists just below the FMR transition in the 70 nm film; its origin is open. Vortices remain a possible contributor.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: Fig. S3; paper: Fig. S6a; C-002; C-004
- **Would settle it:** Excess damping at fixed T against field angle and history, on stacks with and without Pt.
- **Summary:** The attribution to vortices remains a hypothesis; the evidence offered does not establish it.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04, E-10
- Severity changes in Phase 7: E-06 to Minor, E-09 to Major
- Registry changes made in this phase: none
