# Scrutiny, group B: Magnetism

### B-01: Valley-polarized quarter-metal-like state

**Claim (verbatim).** "For large values of D and small electron doping, a robust, hysteretic anomalous Hall effect is observed, consistent with valley polarization in a quartermetal like state." (p. 5; abstract ('valley imbalanced quarter metals'))

**Internal evidence.** R_xy at 20 mK is hysteretic with a coercive field near 0.08 T (Fig. 2c). The FFT at the large-D point (star, Fig. S3e) has one main peak at about 0.9 of n0, as expected when one flavour holds nearly all carriers.

**Literature.** Hysteretic anomalous Hall signals in quarter metals are reported for R2G and R3G [C-002].

**Alternatives.** Hysteresis from contacts or a ferromagnetic contaminant would not depend on n and D so as to appear only in this region; the paper shows one point, not a map of R_xy.

**Standard practice.** A Hall map or a non-hysteretic control point would be good to have (P-4); the two independent signatures are sufficient for the hedged wording.

**Strongest reading.** A valley-polarized state consistent with a quarter metal exists at large D.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c; Fig. S3e
- **Summary:** Hysteretic anomalous Hall effect plus a dominant single quantum-oscillation frequency near the full density.

### B-02: Broad regimes of spontaneous spin polarization

**Claim (verbatim).** "the surface states host a variety of ferromagnetic phases, including both valley imbalanced quarter metals and broad regimes of density in which the system spontaneously spin polarizes." (Abstract; p. 5, Fig. 2e)

**Internal evidence.** The difference of fringe fields at B∥ = ±20 mT is large (hundreds of nT) over broad bands and switches on sharply (Fig. 2e, Fig. S5e). The boundaries of the same phases move with in-plane as well as out-of-plane field in C_pen (Fig. S3b,c), which is what a Zeeman-coupled moment does.

**Literature.** A spin-polarized half metal is reported in rhombohedral trilayer graphene [C-006].

**Alternatives.** Orbital moments respond mainly to B⊥; the sample-edge geometry and the difference measurement suppress them, and the in-plane field motion of the boundaries argues for spin. Slow or paramagnetic response is not excluded by hysteresis data (none shown), but an abrupt onset of order 10^12 μB/cm² at 20 mT is not paramagnetic. Two different B⊥ values (22 and 20 mT) are used in the two measurements.

**Standard practice.** Zero-field or hysteresis data would strengthen 'spontaneous' (P-15); not required for the claim.

**Strongest reading.** Broad density regimes carry a spin moment that appears without appreciable field.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S5e; Fig. S3b,c
- **Summary:** A field-reversible stray-field signal with sharp onsets, and thermodynamic boundaries that move with both field directions.

### B-03: Magnetization estimate from the fringe field

**Claim (verbatim).** "Given the finite size of the sample, our measurement thus appears consistent with polarization of a substantial fraction of the surface carriers." (p. 5)

**Internal evidence.** B = μ0 m / (2πh) with m = 5×10^12 μB/cm² = 4.6×10^-7 A and h = 180 nm gives 5.1×10^-7 T (recomputed). Fig. 2e plots the difference between measurements at B∥ = +20 mT and −20 mT. If the moment reverses with B∥, the difference is twice the field of one magnetization, so 500 nT corresponds to m ≈ 2.5×10^12 μB/cm², unless the reported B was halved; the paper does not say it was.

**Literature.** Standard magnetostatics.

**Alternatives.** Finite sample size and tip height would change the conversion by a further geometric factor, which the text acknowledges.

**Standard practice.** State what is plotted and use it consistently (P-11).

**Strongest reading.** The moment is of order 10^12 μB/cm², a sizeable part of the carrier density; the factor-of-two convention is unresolved.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e caption (plotted data is the difference of two field polarities)
- **Would settle it:** State whether the plotted B is the full or half difference, and redo the estimate.
- **Summary:** The formula applied to a single magnetization gives 515 nT, but the plotted signal is a two-polarity difference, which would imply about half that magnetization.

### B-04: Superconductivity coincides with onset of spin polarization

**Claim (verbatim).** "Comparing Figs. 2a,b and e shows that superconductivity appears precisely at the onset of spontaneous spin polarization on the rhombohedral graphene surfaces." (p. 5)

**Internal evidence.** Fig. 3d,e and Fig. S6e,f place SC1 and SC2 next to a C_pen transition measured over the same range. The magnetometry in Fig. 2e is Device 1 at 350 mK, while superconductivity is Device 2 below 100 mK; no gate-alignment uncertainty between them is given.

**Literature.** None needed.

**Alternatives.** Cross-device offsets in n and D of order 10^11 cm^-2 would be comparable to pocket widths.

**Standard practice.** Same-device, same-cooldown overlay with a stated alignment uncertainty (P-10).

**Strongest reading.** The pockets lie close to spin transitions; 'precisely' holds where same-device capacitance is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 caption (transport Device 2; magnetometry Device 1, 350 mK)
- **Would settle it:** Overlay magnetometry and transport from one device with the alignment error stated.
- **Summary:** 'Precisely' is shown on one device only for some pockets; the magnetometry comparison is across devices and temperatures.

### B-05: Spin-polarized phases favoured by field

**Check.** In Fig. S3b,c both boundaries shift toward the unpolarized phase by similar amounts for the two field directions, as Zeeman coupling predicts.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S3b,c
- **Summary:** The transition lines move into the unpolarized side similarly for B∥ and B⊥.

### B-06: Agreement with Hartree-Fock shows DOS-driven magnetism

**Claim (verbatim).** "This agreement is tantamount to the statement that the magnetism is driven by the elevated density of states of the flat surface bands." (p. 5)

**Internal evidence.** Fig. 2f shows broad agreement in where polarization occurs, but the model also polarizes near the band edge where none is measured, which the paper reports. The calculation takes ε = 10, two spin flavours and only ferromagnetic and layer-antiferromagnetic starting states.

**Literature.** Stoner-type mechanisms are standard for these systems [C-001].

**Alternatives.** Any interacting model with a large surface DOS and a chosen interaction strength would polarize in a similar region.

**Standard practice.** 'Tantamount' would need the dependence on ε and on competing states.

**Strongest reading.** The measured polarized regions are consistent with a Stoner picture driven by the surface-band DOS.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f; Methods p. 13
- **Would settle it:** Show the calculated phase boundaries for a range of ε and additional candidate states.
- **Summary:** Approximate agreement with a two-flavour model with a chosen ε and two trial states is consistent with, not equivalent to, a DOS-driven mechanism.

### B-07: Onset of spin polarization lies at finite doping

**Check.** Fig. S5e shows zero signal up to D ≈ −0.4 V/nm on one side and beyond D ≈ −0.17 V/nm on the other, with C_sym still at its dual-surface value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S5e
- **Summary:** The line cut shows the moment switching on well inside the dual-surface region.

### B-08: Anomalous Hall signal to 8 K, above thinner layers

**Claim (verbatim).** "anomalous Hall signals persist to at least 8K, as shown in Fig. 2c, considerably higher than the 1-3K reported for R2G and R3G[16]." (p. 5, Fig. 2c)

**Internal evidence.** In Fig. 2c the 6 K and 8 K curves are S-shaped through zero with no visible hysteresis, and each temperature is taken at a different (n, D) point. The 8 K curvature is weak.

**Literature.** Holleis et al. define their Curie temperature as where the anomalous Hall step of the ordered state vanishes, about 1 K (R2G) and 3 K (R3G) [C-002].

**Alternatives.** A large, field-alignable valley susceptibility above the ordering temperature would give the same S-shaped R_xy; the cited work itself reports isospin fluctuations well above T_C.

**Standard practice.** Compare like with like: temperature of vanishing hysteresis or a Curie-Weiss/Arrott analysis at one fixed point.

**Strongest reading.** A non-linear anomalous Hall response survives to 8 K at nearby gate points; the ordering temperature is not determined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c; C-002
- **Would settle it:** R_xy hysteresis versus temperature at a single (n, D), with the coercive field or remanence followed to zero.
- **Summary:** The 6-8 K curves show a non-linear Hall response without hysteresis; the cited 1-3 K are the temperatures where the hysteretic step vanishes.

### B-09: High Curie temperature from flat-band degeneracy

**Claim (verbatim).** "The high Curie temperature likely arises from the large quasi-degeneracy of the flat band surface states, resulting in a higher density for the quarter metal phases and consequently a higher Coulomb energy." (p. 5)

**Internal evidence.** The text gives a heuristic: larger density, larger Coulomb energy. No scaling with density or thickness is shown.

**Literature.** None cited.

**Alternatives.** Disorder, domain structure or fluctuation effects could set the temperature of the Hall non-linearity.

**Standard practice.** A mechanism claim would show the temperature scale against density or N.

**Strongest reading.** A plausible hypothesis, correctly worded 'likely'.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-08
- **Basis:** paper: p. 5
- **Would settle it:** Temperature scale of the hysteretic Hall signal against carrier density or layer number.
- **Summary:** The Curie temperature is not established (B-08) and the mechanism is not tested.

## Group B summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-08
- Registry changes made in this phase: none
